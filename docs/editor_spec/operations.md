# Operations (31) with contracts and the three-backend classification

Backends: **Scintilla** (as is), **ui2** (`code_editor`: ui/component_editor*.v, ui/text_editor.v of vlang/ui2 master 7cffd01), **headless** (a plain text buffer, no view). Status: as-is / exists / close / partial / missing / n/a.

## OP01 read_caret_line_col: 4 site(s)

- Sites (lines of ide.zbr): 238, 239, 242, 243. Messages: SCI_GETCURRENTPOS x2, SCI_LINEFROMPOSITION x1, SCI_GETCOLUMN x1.
- Serves: status line (every frame); run tool (caret line/col to ${line}/${col}, word under caret); rename (restore caret); next bookmark; auto-indent.
- Callers of its helper(s) in ide.zbr: cursorLine 14, cursorCol 6.
- **Inputs:** none
- **Reads:** caret position (byte offset into the UTF-8 document), then its line (0-based) and its column
- **Leaves:** nothing
- **Must hold afterwards:** the line is 0-based; the column is SCI_GETCOLUMN: the display column with tabs expanded to tab stops, not a byte or character offset
- **Scintilla does for free:** caret tracking through edits, tab expansion at the control tab width, byte to line mapping
- **scintilla: as-is.** SCI_GETCURRENTPOS, SCI_LINEFROMPOSITION, SCI_GETCOLUMN
- **ui2: close.** CodeEditorConfig.selection (TextSelection, runes) is the caret as the application last read it; code_position(text, offset) gives line and column in runes. Missing: the tab-expanded column the IDE actually gets today.
- **headless: partial.** trivial on a string + caret offset; today the tui hatch returns 0 for every call, so Ln 1 Col 1 forever

## OP02 goto_line_col_reveal: 3 site(s)

- Sites (lines of ide.zbr): 246, 247, 248. Messages: SCI_POSITIONFROMLINE x1, SCI_GOTOPOS x1, SCI_SCROLLCARET x1.
- Serves: jump to definition/reference/symbol; goto line; jump to test/diagnostic; search/replace report; debugger stop line; reload and rename (restore caret); coverage jump; next bookmark.
- Callers of its helper(s) in ide.zbr: gotoLineCol 13.
- **Inputs:** line (0-based), col (added to the line start as a byte offset)
- **Reads:** start offset of the line
- **Leaves:** caret at line start + col, selection collapsed, view scrolled so the caret is visible
- **Must hold afterwards:** caret visible afterwards; a line beyond the end is clamped by Scintilla; col is NOT clamped to the line length (a col past the line end lands on a later line)
- **Scintilla does for free:** clamping of the position, selection collapse on GOTOPOS, the scroll policy of SCROLLCARET
- **scintilla: as-is.** SCI_POSITIONFROMLINE, SCI_GOTOPOS, SCI_SCROLLCARET
- **ui2: close.** code_offset(text, line, column) + text_area_set_selection for the caret, code_editor_reveal(config, range) returns CodeScrollRequests; the application applies them. Offsets are runes.
- **headless: exists.** offset arithmetic on the text; "reveal" is a no-op

## OP03 line_count_for_goto_clamp: 1 site(s)

- Sites (lines of ide.zbr): 1646. Messages: SCI_GETLINECOUNT x1.
- Serves: goto line (toolbar field).
- **Inputs:** none
- **Reads:** number of lines of the current document
- **Leaves:** nothing
- **Must hold afterwards:** an empty document has 1 line (the IDE guards nlines > 0, which is always true in Scintilla)
- **Scintilla does for free:** line counting, including a last empty line after a trailing newline
- **scintilla: as-is.** SCI_GETLINECOUNT
- **ui2: exists.** code_line_count(text)
- **headless: exists.** count of line breaks + 1

## OP04 margin_setup: 4 site(s)

- Sites (lines of ide.zbr): 262, 263, 269, 270. Messages: SCI_SETMARGINTYPEN x1, SCI_SETMARGINWIDTHN x1, SCI_SETMARGINMASKN x1, SCI_SETMARGINSENSITIVEN x1.
- Serves: breakpoints; bookmarks; diagnostic markers; coverage colours; debugger current line.
- **Inputs:** margin 1: symbol margin, 16 px, mask 127 (markers 0..6), sensitive to clicks
- **Reads:** nothing
- **Leaves:** margin 1 shown and clickable; clicks arrive as SCN_MARGINCLICK through takeMarginClick()
- **Must hold afterwards:** the mask includes the background markers (5, 6) or they draw nowhere (comment at 264-268); margin 0 is the line numbers, set up by the host
- **Scintilla does for free:** symbol drawing, hit testing of the margin, delivery of the click with a line number
- **scintilla: as-is.** SCI_SETMARGINTYPEN, SCI_SETMARGINWIDTHN, SCI_SETMARGINMASKN, SCI_SETMARGINSENSITIVEN
- **ui2: missing.** the gutter has line numbers and fold markers only (CodeEditorConfig.line_numbers, folding); code_editor_update decodes a press on a line number or a fold marker, not on a symbol margin. A marker gutter has to be added.
- **headless: n/a.** no view

## OP05 style_diagnostic_marks: 10 site(s)

- Sites (lines of ide.zbr): 252, 253, 254, 255, 256, 257, 258, 259, 260, 261. Messages: SCI_INDICSETSTYLE x2, SCI_INDICSETFORE x2, SCI_MARKERDEFINE x2, SCI_MARKERSETBACK x2, SCI_MARKERSETFORE x2.
- Serves: LSP diagnostics (squiggle colour + margin marker for errors and warnings).
- **Inputs:** indicators 8 and 9: squiggle style, red 0xe05c5c and amber 0xe0b84f; markers 1 and 2: arrow and circle with the same colours (BBGGRR)
- **Reads:** nothing
- **Leaves:** definitions for later INDICATORFILLRANGE and MARKERADD
- **Must hold afterwards:** indicator numbers 8..31 are free for container use (comment line 52); definitions are per control, not per document
- **Scintilla does for free:** squiggle drawing, marker symbol drawing
- **scintilla: as-is.** SCI_INDICSETSTYLE, SCI_INDICSETFORE, SCI_MARKERDEFINE, SCI_MARKERSETBACK, SCI_MARKERSETFORE
- **ui2: close.** CodeDiagnostic{start,end,severity,message,source} + CodeEditorTheme.severity_colors(severity) cover the squiggle and its colours; the margin marker symbol is missing
- **headless: n/a.** no view

## OP06 style_annotation: 4 site(s)

- Sites (lines of ide.zbr): 290, 291, 292, 293. Messages: SCI_ANNOTATIONSETVISIBLE x1, SCI_STYLESETFORE x1, SCI_STYLESETBACK x1, SCI_STYLESETITALIC x1.
- Serves: LSP diagnostics (boxed message under the line).
- **Inputs:** annotation display boxed; style 40: foreground 0x9a9ad0, background 0x2f2823, italic
- **Reads:** nothing
- **Leaves:** annotations (text under a line, a pseudo-line of the view) will draw boxed in style 40
- **Must hold afterwards:** style 40 must not be overwritten by the host styler/theme (the IDE never re-sets it)
- **Scintilla does for free:** layout of an annotation as extra visual lines under its document line
- **scintilla: as-is.** SCI_ANNOTATIONSETVISIBLE, SCI_STYLESETFORE, SCI_STYLESETBACK, SCI_STYLESETITALIC
- **ui2: close.** CodeEditorConfig.inline_diagnostics shows each line's first diagnostic message after its text on the same line; there is no boxed block under a line
- **headless: n/a.** no view

## OP07 style_breakpoint_bookmark: 5 site(s)

- Sites (lines of ide.zbr): 271, 272, 273, 274, 275. Messages: SCI_MARKERDEFINE x2, SCI_MARKERSETBACK x2, SCI_MARKERSETFORE x1.
- Serves: breakpoints (red dot); bookmarks.
- **Inputs:** marker 3 bookmark symbol, back 0xc2b656; marker 0 circle, back and fore 0x3030d0
- **Reads:** nothing
- **Leaves:** definitions for markers 0 and 3
- **Must hold afterwards:** marker 0 is "left to the debugger phase" (comment line 54), marker numbers are the bit positions the mask 127 admits
- **Scintilla does for free:** symbol drawing
- **scintilla: as-is.** SCI_MARKERDEFINE, SCI_MARKERSETBACK, SCI_MARKERSETFORE
- **ui2: missing.** no per-line marker concept
- **headless: n/a.** no view

## OP08 style_coverage: 8 site(s)

- Sites (lines of ide.zbr): 277, 278, 279, 282, 283, 284, 285, 286. Messages: SCI_MARKERDEFINE x2, SCI_MARKERSETBACK x2, SCI_MARKERSETALPHA x2, SCI_MARKERSETLAYER x2.
- Serves: coverage report (green and red line backgrounds).
- **Inputs:** markers 5 and 6: SC_MARK_BACKGROUND, green 0x60c060 alpha 45 and red 0x5050e0 alpha 55, layer under text
- **Reads:** nothing
- **Leaves:** definitions for markers 5 and 6
- **Must hold afterwards:** the layer is UNDER_TEXT, else the dark theme's per-style backgrounds paint over the marker (comment 280-281); the margin mask must include 5 and 6 (OP04)
- **Scintilla does for free:** alpha blending of a whole-line background, layering between marker backgrounds and style backgrounds
- **scintilla: as-is.** SCI_MARKERDEFINE, SCI_MARKERSETBACK, SCI_MARKERSETALPHA, SCI_MARKERSETLAYER
- **ui2: close.** CodeDecoration{start,end,style: fill,color} paints a background behind a range; a whole-line range per line does it. Alpha: fills default to 12% of the colour; a per-decoration alpha is not in the struct
- **headless: n/a.** no view

## OP09 style_debug_line: 3 site(s)

- Sites (lines of ide.zbr): 287, 288, 289. Messages: SCI_MARKERDEFINE x1, SCI_MARKERSETBACK x1, SCI_MARKERSETFORE x1.
- Serves: debugger: current line arrow.
- **Inputs:** marker 4: SC_MARK_ARROW, yellow 0x40d0f0
- **Reads:** nothing
- **Leaves:** definition for marker 4
- **Must hold afterwards:** mask 127 includes bit 4
- **Scintilla does for free:** symbol drawing
- **scintilla: as-is.** SCI_MARKERDEFINE, SCI_MARKERSETBACK, SCI_MARKERSETFORE
- **ui2: missing.** no marker symbols; a CodeDecoration frame or fill could mark the line without the arrow
- **headless: n/a.** no view

## OP10 diagnostics_clear: 8 site(s)

- Sites (lines of ide.zbr): 299, 300, 301, 302, 303, 304, 305, 306. Messages: SCI_GETLENGTH x1, SCI_SETINDICATORCURRENT x2, SCI_INDICATORCLEARRANGE x2, SCI_MARKERDELETEALL x2, SCI_ANNOTATIONCLEARALL x1.
- Serves: LSP diagnostics refresh (called with the new list, also with an empty one).
- **Inputs:** none
- **Reads:** document length (bytes)
- **Leaves:** no squiggle for indicators 8 and 9 anywhere, no marker 1 or 2, no annotation on any line; indicator 9 left as the current indicator
- **Must hold afterwards:** current-indicator state is set before each INDICATORCLEARRANGE (the clear works on whichever indicator is current)
- **Scintilla does for free:** range bookkeeping of indicator runs through edits
- **scintilla: as-is.** SCI_GETLENGTH, SCI_SETINDICATORCURRENT, SCI_INDICATORCLEARRANGE, SCI_MARKERDELETEALL, SCI_ANNOTATIONCLEARALL
- **ui2: exists.** set CodeEditorConfig.diagnostics to []: the model is declarative, so "clear" is "pass the new list"
- **headless: exists.** a list of diagnostics on the buffer

## OP11 diagnostics_place: 9 site(s)

- Sites (lines of ide.zbr): 312, 313, 317, 318, 321, 322, 324, 325, 326. Messages: SCI_POSITIONFROMLINE x2, SCI_SETINDICATORCURRENT x2, SCI_MARKERADD x2, SCI_INDICATORFILLRANGE x1, SCI_ANNOTATIONSETTEXT x1, SCI_ANNOTATIONSETSTYLE x1.
- Serves: LSP diagnostics: squiggle under the range, margin marker, boxed annotation.
- **Inputs:** per diagnostic: line, col, end_line, end_col (LSP, 0-based), severity, message
- **Reads:** start offset of the start line and of the end line
- **Leaves:** squiggle over [start, stop) in indicator 8 (errors, severity <= 1) or 9; marker 1 or 2 on the start line; boxed annotation text on the start line in style 40
- **Must hold afterwards:** stop > start (the IDE widens an empty range to 1 byte); current indicator set BEFORE the fill; one annotation per line (a second diagnostic on the same line replaces the first)
- **Scintilla does for free:** keeping squiggles, markers and annotations attached to text while the user types
- **scintilla: as-is.** SCI_POSITIONFROMLINE, SCI_SETINDICATORCURRENT, SCI_MARKERADD, SCI_INDICATORFILLRANGE, SCI_ANNOTATIONSETTEXT, SCI_ANNOTATIONSETSTYLE
- **ui2: close.** CodeDiagnostic{start,end (rune offsets), severity, message} through code_offset(text,line,col); code_diagnostics_after_edit keeps ranges attached through edits. Margin marker and boxed annotation: see OP04, OP06. Columns must be converted from UTF-16 units.
- **headless: exists.** data only

## OP12 view_state_save: 2 site(s)

- Sites (lines of ide.zbr): 456, 457. Messages: SCI_GETCURRENTPOS x1, SCI_GETFIRSTVISIBLELINE x1.
- Serves: switching tabs; opening a file; rename across buffers.
- Callers of its helper(s) in ide.zbr: saveView 2.
- **Inputs:** none
- **Reads:** caret byte offset, first visible DISPLAY line
- **Leaves:** nothing (the values go into the Buffer)
- **Must hold afterwards:** saved before the document pointer changes (OP13/OP14); first_visible_line is a display line (wrap and folds count), restored with the same message pair
- **Scintilla does for free:** n/a
- **scintilla: as-is.** SCI_GETCURRENTPOS, SCI_GETFIRSTVISIBLELINE
- **ui2: close.** selection from CodeEditorConfig.selection; the scroll offset lives in the scroll element (code_editor_scroll_id(id)), read by the application
- **headless: exists.** caret offset only

## OP13 document_switch_restore_view: 3 site(s)

- Sites (lines of ide.zbr): 468, 472, 473. Messages: SCI_SETDOCPOINTER x1, SCI_GOTOPOS x1, SCI_SETFIRSTVISIBLELINE x1.
- Serves: tab switching; closing a tab; rename across buffers; reload of a hidden buffer.
- Callers of its helper(s) in ide.zbr: showBuffer 3, switchTo 4.
- **Inputs:** document handle (from OP14), caret offset, first visible line
- **Reads:** nothing
- **Leaves:** the control shows that document: its text, styles, markers, indicators, annotations, undo history and save point; caret and scroll as restored
- **Must hold afterwards:** host restyles after the swap (ed.restyle(), outside sci); the caret is set BEFORE the scroll (GOTOPOS then SETFIRSTVISIBLELINE)
- **Scintilla does for free:** per-document undo stack, save point, markers, indicators and annotations (instances); lexer state
- **scintilla: as-is.** SCI_SETDOCPOINTER, SCI_GOTOPOS, SCI_SETFIRSTVISIBLELINE
- **ui2: missing.** CodeEditorConfig.text is one string; there is no document object. The application keeps one text + undo history + marker set per buffer and passes the current one in. Undo history in particular is native to the text area (see component_editor_edit.v: "keeps the change undoable on AppKit") and not an API.
- **headless: exists.** a list of Buffer objects; that is what the tui path already does with Buffer.text

## OP14 document_new_clean: 8 site(s)

- Sites (lines of ide.zbr): 512, 514, 517, 518, 1301, 1303, 1306, 1307. Messages: SCI_CREATEDOCUMENT x2, SCI_SETDOCPOINTER x2, SCI_EMPTYUNDOBUFFER x2, SCI_SETSAVEPOINT x2.
- Serves: open file; startup files given on the command line (documents backfilled on the first tick).
- **Inputs:** text (via the non-sci setText), language
- **Reads:** nothing
- **Leaves:** a new document attached to the control holding the text, with an empty undo buffer and the save point set: not modified
- **Must hold afterwards:** order: CREATEDOCUMENT, SETDOCPOINTER, setLanguage, setText, EMPTYUNDOBUFFER, SETSAVEPOINT; the creating reference is the IDE's (refcount 1) and is released in OP15; the host returns 0 for CREATEDOCUMENT on tui, which is how the IDE tells the backends apart
- **Scintilla does for free:** document object lifetime and reference counting, undo buffer, modified flag
- **scintilla: as-is.** SCI_CREATEDOCUMENT, SCI_SETDOCPOINTER, SCI_EMPTYUNDOBUFFER, SCI_SETSAVEPOINT
- **ui2: missing.** no document, undo buffer or save point; the application stores text + saved_text per buffer
- **headless: exists.** Buffer(text); modified = text != saved_text

## OP15 document_close_release: 2 site(s)

- Sites (lines of ide.zbr): 555, 559. Messages: SCI_SETDOCPOINTER x1, SCI_RELEASEDOCUMENT x1.
- Serves: close tab.
- **Inputs:** the closed buffer's document handle
- **Reads:** nothing
- **Leaves:** the control shows the base document when no buffer remains (or the next buffer via OP13); the closed document's reference is dropped
- **Must hold afterwards:** RELEASEDOCUMENT only after the control has been pointed elsewhere (showBuffer or the base doc); the base document holds an extra reference (OP16) so it survives
- **Scintilla does for free:** freeing the document when the last reference goes
- **scintilla: as-is.** SCI_SETDOCPOINTER, SCI_RELEASEDOCUMENT
- **ui2: missing.** drop the buffer's data; nothing to release
- **headless: exists.** remove from the list

## OP16 document_base_adopt: 2 site(s)

- Sites (lines of ide.zbr): 1292, 1294. Messages: SCI_GETDOCPOINTER x1, SCI_ADDREFDOCUMENT x1.
- Serves: startup (once, first tick).
- **Inputs:** none
- **Reads:** the control's initial document
- **Leaves:** an extra reference on it so it outlives being swapped out
- **Must hold afterwards:** runs on the first tick, after the first render created the native control (comment 1286-1287); on tui GETDOCPOINTER is 0 and nothing is added
- **Scintilla does for free:** reference counting
- **scintilla: as-is.** SCI_GETDOCPOINTER, SCI_ADDREFDOCUMENT
- **ui2: missing.** no documents
- **headless: n/a.** no documents

## OP17 reload_hidden_document: 4 site(s)

- Sites (lines of ide.zbr): 1078, 1079, 1081, 1082. Messages: SCI_GETDOCPOINTER x1, SCI_SETDOCPOINTER x2, SCI_SETSAVEPOINT x1.
- Serves: tool that rewrites a file (formatter) while the file is open in a hidden tab.
- **Inputs:** path, new text
- **Reads:** the current document pointer
- **Leaves:** the hidden buffer's document holds the new text and is marked saved; the control shows the same document as before
- **Must hold afterwards:** the swap is out and back in one synchronous block (no render in between); the caret and scroll of the visible document are unchanged; the undo history of the hidden document is NOT cut
- **Scintilla does for free:** editing a document that is not the visible one
- **scintilla: as-is.** SCI_GETDOCPOINTER, SCI_SETDOCPOINTER, SCI_SETSAVEPOINT
- **ui2: close.** replace the stored text of a hidden buffer; no swapping needed
- **headless: exists.** hb.text = text

## OP18 reload_current_clean: 1 site(s)

- Sites (lines of ide.zbr): 1070. Messages: SCI_SETSAVEPOINT x1.
- Serves: tool that rewrites the current file (formatter, "reload" tools).
- **Inputs:** new text (via setText)
- **Reads:** nothing
- **Leaves:** current document replaced by the new text and marked saved; the undo history is kept
- **Must hold afterwards:** SETSAVEPOINT after setText; the caller restores the caret with OP01 + OP02 (line, col 0); markers and annotations of the replaced lines are gone (SETTEXT deletes lines)
- **Scintilla does for free:** n/a
- **scintilla: as-is.** SCI_SETSAVEPOINT
- **ui2: close.** set CodeEditorConfig.text; an application-owned saved flag
- **headless: exists.** text = new; saved = true

## OP19 save_if_dirty: 6 site(s)

- Sites (lines of ide.zbr): 919, 924, 1030, 1035, 1094, 1099. Messages: SCI_GETMODIFY x3, SCI_SETSAVEPOINT x3.
- Serves: run tests; run current file; run tool on the file.
- **Inputs:** current buffer path and text (getText)
- **Reads:** modified flag; then the file on disk (File.read, outside sci) when the flag says clean
- **Leaves:** file written and save point set when dirty
- **Must hold afterwards:** dirty = GETMODIFY != 0 OR text != file content: the second clause exists because the tui hatch answers 0 to everything (comment 1087-1090); SETSAVEPOINT only after the write
- **Scintilla does for free:** the modified flag (undo-aware: undoing back to the save point makes it clean again)
- **scintilla: as-is.** SCI_GETMODIFY, SCI_SETSAVEPOINT
- **ui2: close.** no modified flag; the comparison text != saved_text is the whole of it, application-side
- **headless: exists.** the comparison clause is already the headless implementation

## OP20 mark_saved: 2 site(s)

- Sites (lines of ide.zbr): 1134, 1475. Messages: SCI_SETSAVEPOINT x2.
- Serves: Save (Ctrl+S); debug start (writes the file first).
- **Inputs:** none
- **Reads:** nothing
- **Leaves:** the current document's save point = now
- **Must hold afterwards:** called right after File.write of getText()
- **Scintilla does for free:** n/a
- **scintilla: as-is.** SCI_SETSAVEPOINT
- **ui2: close.** application-side saved_text = text
- **headless: exists.** saved = text

## OP21 query_modified: 3 site(s)

- Sites (lines of ide.zbr): 1496, 1943, 2004. Messages: SCI_GETMODIFY x3.
- Serves: close tab guard (refuse once); tab label dirty mark (every frame); status line dirty mark (every frame).
- **Inputs:** none
- **Reads:** modified flag of the current document
- **Leaves:** nothing
- **Must hold afterwards:** cheap: called in view(), every frame, twice; reflects undo/redo back to the save point
- **Scintilla does for free:** the flag and its undo awareness
- **scintilla: as-is.** SCI_GETMODIFY
- **ui2: close.** text != saved_text each frame, or a flag updated on the text area's edit action
- **headless: partial.** tui stub returns 0 (never modified)

## OP22 marker_toggle: 3 site(s)

- Sites (lines of ide.zbr): 653, 655, 657. Messages: SCI_MARKERGET x1, SCI_MARKERDELETE x1, SCI_MARKERADD x1.
- Serves: breakpoint toggle by margin click; bookmark toggle button.
- Callers of its helper(s) in ide.zbr: toggleMarker 3.
- **Inputs:** line (0-based), marker number
- **Reads:** marker bit mask of the line (MARKERGET)
- **Leaves:** the marker present on the line iff it was absent
- **Must hold afterwards:** the IDE tests the bit with integer arithmetic (markerBit)
- **Scintilla does for free:** marker storage that follows lines through edits
- **scintilla: as-is.** SCI_MARKERGET, SCI_MARKERDELETE, SCI_MARKERADD
- **ui2: missing.** no markers; the application keeps {line set per marker} and would have to move them on edits (code_map_range / code_diagnostics_after_edit are the pieces to build on)
- **headless: exists.** set of lines per marker

## OP23 marker_scan: 3 site(s)

- Sites (lines of ide.zbr): 664, 1727, 1729. Messages: SCI_MARKERNEXT x3.
- Serves: send breakpoints to the debugger (all lines with marker 0); next bookmark (wraps).
- Callers of its helper(s) in ide.zbr: markerLines 3.
- **Inputs:** start line, marker mask (bit)
- **Reads:** the first line >= start carrying any marker of the mask, or -1
- **Leaves:** nothing
- **Must hold afterwards:** returns -1 when none, loop advances by l + 1; the bookmark scan passes the literal mask 8 (bit 3 = MARKER_BOOKMARK = 3), the breakpoint scan passes markerBit(MARKER_BREAK)
- **Scintilla does for free:** scan over the marker storage
- **scintilla: as-is.** SCI_MARKERNEXT
- **ui2: missing.** no markers
- **headless: exists.** sorted set lookup

## OP24 find_forward_wrap_select: 10 site(s)

- Sites (lines of ide.zbr): 699, 700, 701, 702, 703, 705, 706, 707, 709, 710. Messages: SCI_GETLENGTH x1, SCI_SETSEARCHFLAGS x1, SCI_SETTARGETSTART x2, SCI_SETTARGETEND x2, SCI_SEARCHINTARGET x2, SCI_SETSEL x1, SCI_SCROLLCARET x1.
- Serves: Find next; first step of Replace one.
- Callers of its helper(s) in ide.zbr: findFrom 1.
- **Inputs:** needle, start offset
- **Reads:** document length
- **Leaves:** on a hit: the match selected and scrolled into view; the search target left set to the match; search flags = match case only
- **Must hold afterwards:** plain text, case sensitive; searches [from, end) and then once [0, end); needle.len is the byte length passed as the SEARCHINTARGET length; returns the match start or -1
- **Scintilla does for free:** the byte search over the document, the target mechanism, selection and reveal
- **scintilla: as-is.** SCI_GETLENGTH, SCI_SETSEARCHFLAGS, SCI_SETTARGETSTART, SCI_SETTARGETEND, SCI_SEARCHINTARGET (string), SCI_SETSEL, SCI_SCROLLCARET
- **ui2: exists.** code_search(text, query, CodeSearchOptions) -> []CodeRange, code_search_next_index(matches, pos, forward) wraps; selection via text_area_set_selection and code_editor_reveal. Rune offsets.
- **headless: exists.** string find with wrap

## OP25 find_report_line: 2 site(s)

- Sites (lines of ide.zbr): 715, 720. Messages: SCI_GETSELECTIONEND x1, SCI_LINEFROMPOSITION x1.
- Serves: Find next (start from the selection end; "found at line N").
- **Inputs:** none
- **Reads:** selection end offset; the line of a position
- **Leaves:** nothing
- **Must hold afterwards:** selection end is the search start so repeated Find next advances
- **Scintilla does for free:** selection
- **scintilla: as-is.** SCI_GETSELECTIONEND, SCI_LINEFROMPOSITION
- **ui2: close.** selection from CodeEditorConfig.selection, code_position(text, offset)
- **headless: partial.** needs a selection model on the buffer

## OP26 replace_one: 6 site(s)

- Sites (lines of ide.zbr): 725, 726, 728, 729, 730, 731. Messages: SCI_GETSELECTIONSTART x1, SCI_GETSELECTIONEND x1, SCI_SETTARGETSTART x1, SCI_SETTARGETEND x1, SCI_REPLACETARGET x1, SCI_SETSEL x1.
- Serves: Replace.
- Callers of its helper(s) in ide.zbr: replaceOne 1.
- **Inputs:** find text, replace text
- **Reads:** selection start and end
- **Leaves:** if the selection equals the needle in length: it is replaced and the caret placed after the replacement; then Find next runs
- **Must hold afterwards:** the IDE compares only the selection LENGTH with the needle length, not its content (a selection of the right length that is not a hit is replaced); target set explicitly to the selection before REPLACETARGET
- **Scintilla does for free:** the replacement as one undoable edit, caret handling
- **scintilla: as-is.** SCI_GETSELECTIONSTART, SCI_GETSELECTIONEND, SCI_SETTARGETSTART, SCI_SETTARGETEND, SCI_REPLACETARGET (string), SCI_SETSEL
- **ui2: exists.** code_search_replace(text, matches, index, replacement) -> ?CodeEdit
- **headless: exists.** string splice

## OP27 replace_all: 6 site(s)

- Sites (lines of ide.zbr): 741, 742, 743, 744, 745, 748. Messages: SCI_GETLENGTH x1, SCI_SETSEARCHFLAGS x1, SCI_SETTARGETSTART x1, SCI_SETTARGETEND x1, SCI_SEARCHINTARGET x1, SCI_REPLACETARGET x1.
- Serves: Replace all.
- Callers of its helper(s) in ide.zbr: replaceAll 1.
- **Inputs:** find text, replace text
- **Reads:** document length each iteration
- **Leaves:** every occurrence replaced from the start, left to right, no wrap; count reported
- **Must hold afterwards:** REPLACETARGET at 748 is called WITHOUT setting the target: it uses the match that SEARCHINTARGET just left as the target (see "unstated dependencies"); the next search starts after the replacement; capped at 100000
- **Scintilla does for free:** each replacement as an undo step (not grouped: no BEGINUNDOACTION anywhere in the IDE)
- **scintilla: as-is.** SCI_GETLENGTH, SCI_SETSEARCHFLAGS, SCI_SETTARGETSTART, SCI_SETTARGETEND, SCI_SEARCHINTARGET, SCI_REPLACETARGET
- **ui2: exists.** code_search_replace_all(text, matches, replacement) -> ?CodeEdit (one edit)
- **headless: exists.** string replace

## OP28 coverage_paint: 3 site(s)

- Sites (lines of ide.zbr): 984, 985, 998. Messages: SCI_MARKERDELETEALL x2, SCI_MARKERADD x1.
- Serves: coverage report: colour the current buffer's lines (also re-applied on every buffer switch).
- Callers of its helper(s) in ide.zbr: coverageApply 3, coverageClear 3.
- **Inputs:** lists of (line, covered) from the report (1-based, converted with -1)
- **Reads:** nothing
- **Leaves:** markers 5 on covered and 6 on uncovered lines, the others cleared; clear alone when the buffer is edited (takeModified)
- **Must hold afterwards:** markers live in the document, so a hidden buffer keeps its colours (comment 981); a line past the end is ignored by Scintilla (MARKERADD returns -1)
- **Scintilla does for free:** marker storage per document, following lines through edits (the IDE clears on edit instead)
- **scintilla: as-is.** SCI_MARKERDELETEALL, SCI_MARKERADD
- **ui2: close.** CodeEditorConfig.decorations (fill per line range); per-buffer decoration lists in the application; code_decorations_after_edit shifts them
- **headless: exists.** data

## OP29 debug_line_mark: 4 site(s)

- Sites (lines of ide.zbr): 1159, 1172, 1196, 1235. Messages: SCI_MARKERDELETEALL x3, SCI_MARKERADD x1.
- Serves: debugger: arrow on the stopped line, cleared on continue/stop.
- **Inputs:** line (0-based) of the top frame
- **Reads:** nothing
- **Leaves:** marker 4 on exactly that line, or on no line
- **Must hold afterwards:** MARKERDELETEALL first, then MARKERADD (never two arrows); set only when the buffer shown is the stopped file (same_file logic)
- **Scintilla does for free:** marker drawing
- **scintilla: as-is.** SCI_MARKERDELETEALL, SCI_MARKERADD
- **ui2: close.** one CodeDecoration (frame or fill) on the line; no arrow glyph
- **headless: exists.** one optional line number

## OP30 auto_indent_insert: 1 site(s)

- Sites (lines of ide.zbr): 642. Messages: SCI_REPLACESEL x1.
- Serves: Enter indents the new line (runs from the char-added notification for \n).
- Callers of its helper(s) in ide.zbr: autoIndent 1.
- **Inputs:** indent string computed by textops.indentFor(language, text, line)
- **Reads:** nothing
- **Leaves:** the indent inserted at the caret, replacing the selection, caret after it
- **Must hold afterwards:** called after the newline is already in the document (SCN_CHARADDED 10): the caret is on the new line; the text passed to indentFor is the whole document
- **Scintilla does for free:** replace-selection semantics, one undo step per call
- **scintilla: as-is.** SCI_REPLACESEL (string)
- **ui2: exists.** code_edit_newline(text, selection, CodeEditSettings{smart_indent}) does the whole Enter in one edit, so the IDE's indentFor would be redundant
- **headless: exists.** string splice; indentFor is already pure

## OP31 pane_reveal_end: 1 site(s)

- Sites (lines of ide.zbr): 797. Messages: SCI_GOTOLINE x1.
- Serves: gates pane (build/gate output) scrolls to the bottom after each refresh.
- **Inputs:** line number = number of lines (one past the last newline)
- **Reads:** nothing
- **Leaves:** caret on the last line and that line visible, in a read-only pane
- **Must hold afterwards:** the pane is made writable (setReadOnly false), set, and read-only again around the text change; GOTOLINE clamps and reveals the caret on its own
- **Scintilla does for free:** clamping and the automatic scroll of GOTOLINE
- **scintilla: as-is.** SCI_GOTOLINE
- **ui2: close.** read_only: true + code_editor_reveal on the last range
- **headless: n/a.** no view
