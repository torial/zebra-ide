# Every `sci(` / `sciStr(` site of src/ide.zbr (131)

| # | line | call | message | w | l | result read | function / handler | operation |
|---|---|---|---|---|---|---|---|---|
| 1 | 238 | sci | SCI_GETCURRENTPOS | `0` | `0` | yes (assigned) | cursorLine | OP01 read_caret_line_col |
| 2 | 239 | sci | SCI_LINEFROMPOSITION | `pos` | `0` | yes (returned) | cursorLine | OP01 read_caret_line_col |
| 3 | 242 | sci | SCI_GETCURRENTPOS | `0` | `0` | yes (assigned) | cursorCol | OP01 read_caret_line_col |
| 4 | 243 | sci | SCI_GETCOLUMN | `pos` | `0` | yes (returned) | cursorCol | OP01 read_caret_line_col |
| 5 | 246 | sci | SCI_POSITIONFROMLINE | `line` | `0` | yes (assigned) | gotoLineCol | OP02 goto_line_col_reveal |
| 6 | 247 | sci | SCI_GOTOPOS | `pos` | `0` | no | gotoLineCol | OP02 goto_line_col_reveal |
| 7 | 248 | sci | SCI_SCROLLCARET | `0` | `0` | no | gotoLineCol | OP02 goto_line_col_reveal |
| 8 | 252 | sci | SCI_INDICSETSTYLE | `INDIC_ERROR` | `INDIC_SQUIGGLE` | no | configureOverlay | OP05 style_diagnostic_marks |
| 9 | 253 | sci | SCI_INDICSETFORE | `INDIC_ERROR` | `0x5c5ce0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 10 | 254 | sci | SCI_INDICSETSTYLE | `INDIC_WARN` | `INDIC_SQUIGGLE` | no | configureOverlay | OP05 style_diagnostic_marks |
| 11 | 255 | sci | SCI_INDICSETFORE | `INDIC_WARN` | `0x4fb8e0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 12 | 256 | sci | SCI_MARKERDEFINE | `MARKER_ERROR` | `SC_MARK_SHORTARROW` | no | configureOverlay | OP05 style_diagnostic_marks |
| 13 | 257 | sci | SCI_MARKERSETBACK | `MARKER_ERROR` | `0x5c5ce0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 14 | 258 | sci | SCI_MARKERSETFORE | `MARKER_ERROR` | `0x5c5ce0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 15 | 259 | sci | SCI_MARKERDEFINE | `MARKER_WARN` | `SC_MARK_CIRCLE` | no | configureOverlay | OP05 style_diagnostic_marks |
| 16 | 260 | sci | SCI_MARKERSETBACK | `MARKER_WARN` | `0x4fb8e0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 17 | 261 | sci | SCI_MARKERSETFORE | `MARKER_WARN` | `0x4fb8e0` | no | configureOverlay | OP05 style_diagnostic_marks |
| 18 | 262 | sci | SCI_SETMARGINTYPEN | `MARGIN_MARKS` | `SC_MARGIN_SYMBOL` | no | configureOverlay | OP04 margin_setup |
| 19 | 263 | sci | SCI_SETMARGINWIDTHN | `MARGIN_MARKS` | `16` | no | configureOverlay | OP04 margin_setup |
| 20 | 269 | sci | SCI_SETMARGINMASKN | `MARGIN_MARKS` | `127` | no | configureOverlay | OP04 margin_setup |
| 21 | 270 | sci | SCI_SETMARGINSENSITIVEN | `MARGIN_MARKS` | `1` | no | configureOverlay | OP04 margin_setup |
| 22 | 271 | sci | SCI_MARKERDEFINE | `MARKER_BOOKMARK` | `SC_MARK_BOOKMARK` | no | configureOverlay | OP07 style_breakpoint_bookmark |
| 23 | 272 | sci | SCI_MARKERSETBACK | `MARKER_BOOKMARK` | `0xc2b656` | no | configureOverlay | OP07 style_breakpoint_bookmark |
| 24 | 273 | sci | SCI_MARKERDEFINE | `MARKER_BREAK` | `SC_MARK_CIRCLE` | no | configureOverlay | OP07 style_breakpoint_bookmark |
| 25 | 274 | sci | SCI_MARKERSETBACK | `MARKER_BREAK` | `0x3030d0` | no | configureOverlay | OP07 style_breakpoint_bookmark |
| 26 | 275 | sci | SCI_MARKERSETFORE | `MARKER_BREAK` | `0x3030d0` | no | configureOverlay | OP07 style_breakpoint_bookmark |
| 27 | 277 | sci | SCI_MARKERDEFINE | `MARKER_COVERED` | `SC_MARK_BACKGROUND` | no | configureOverlay | OP08 style_coverage |
| 28 | 278 | sci | SCI_MARKERSETBACK | `MARKER_COVERED` | `0x60c060` | no | configureOverlay | OP08 style_coverage |
| 29 | 279 | sci | SCI_MARKERSETALPHA | `MARKER_COVERED` | `45` | no | configureOverlay | OP08 style_coverage |
| 30 | 282 | sci | SCI_MARKERSETLAYER | `MARKER_COVERED` | `SC_LAYER_UNDER_TEXT` | no | configureOverlay | OP08 style_coverage |
| 31 | 283 | sci | SCI_MARKERDEFINE | `MARKER_UNCOVERED` | `SC_MARK_BACKGROUND` | no | configureOverlay | OP08 style_coverage |
| 32 | 284 | sci | SCI_MARKERSETBACK | `MARKER_UNCOVERED` | `0x5050e0` | no | configureOverlay | OP08 style_coverage |
| 33 | 285 | sci | SCI_MARKERSETALPHA | `MARKER_UNCOVERED` | `55` | no | configureOverlay | OP08 style_coverage |
| 34 | 286 | sci | SCI_MARKERSETLAYER | `MARKER_UNCOVERED` | `SC_LAYER_UNDER_TEXT` | no | configureOverlay | OP08 style_coverage |
| 35 | 287 | sci | SCI_MARKERDEFINE | `MARKER_CURRENT` | `SC_MARK_ARROW` | no | configureOverlay | OP09 style_debug_line |
| 36 | 288 | sci | SCI_MARKERSETBACK | `MARKER_CURRENT` | `0x40d0f0` | no | configureOverlay | OP09 style_debug_line |
| 37 | 289 | sci | SCI_MARKERSETFORE | `MARKER_CURRENT` | `0x40d0f0` | no | configureOverlay | OP09 style_debug_line |
| 38 | 290 | sci | SCI_ANNOTATIONSETVISIBLE | `ANNOTATION_BOXED` | `0` | no | configureOverlay | OP06 style_annotation |
| 39 | 291 | sci | SCI_STYLESETFORE | `STYLE_ANNOT` | `0x9a9ad0` | no | configureOverlay | OP06 style_annotation |
| 40 | 292 | sci | SCI_STYLESETBACK | `STYLE_ANNOT` | `0x2f2823` | no | configureOverlay | OP06 style_annotation |
| 41 | 293 | sci | SCI_STYLESETITALIC | `STYLE_ANNOT` | `1` | no | configureOverlay | OP06 style_annotation |
| 42 | 299 | sci | SCI_GETLENGTH | `0` | `0` | yes (assigned) | applyDiagnostics | OP10 diagnostics_clear |
| 43 | 300 | sci | SCI_SETINDICATORCURRENT | `INDIC_ERROR` | `0` | no | applyDiagnostics | OP10 diagnostics_clear |
| 44 | 301 | sci | SCI_INDICATORCLEARRANGE | `0` | `n` | no | applyDiagnostics | OP10 diagnostics_clear |
| 45 | 302 | sci | SCI_SETINDICATORCURRENT | `INDIC_WARN` | `0` | no | applyDiagnostics | OP10 diagnostics_clear |
| 46 | 303 | sci | SCI_INDICATORCLEARRANGE | `0` | `n` | no | applyDiagnostics | OP10 diagnostics_clear |
| 47 | 304 | sci | SCI_MARKERDELETEALL | `MARKER_ERROR` | `0` | no | applyDiagnostics | OP10 diagnostics_clear |
| 48 | 305 | sci | SCI_MARKERDELETEALL | `MARKER_WARN` | `0` | no | applyDiagnostics | OP10 diagnostics_clear |
| 49 | 306 | sci | SCI_ANNOTATIONCLEARALL | `0` | `0` | no | applyDiagnostics | OP10 diagnostics_clear |
| 50 | 312 | sci | SCI_POSITIONFROMLINE | `d.line` | `0` | yes (assigned) | applyDiagnostics | OP11 diagnostics_place |
| 51 | 313 | sci | SCI_POSITIONFROMLINE | `d.end_line` | `0` | yes (assigned) | applyDiagnostics | OP11 diagnostics_place |
| 52 | 317 | sci | SCI_SETINDICATORCURRENT | `INDIC_ERROR` | `0` | no | applyDiagnostics | OP11 diagnostics_place |
| 53 | 318 | sci | SCI_MARKERADD | `d.line` | `MARKER_ERROR` | no | applyDiagnostics | OP11 diagnostics_place |
| 54 | 321 | sci | SCI_SETINDICATORCURRENT | `INDIC_WARN` | `0` | no | applyDiagnostics | OP11 diagnostics_place |
| 55 | 322 | sci | SCI_MARKERADD | `d.line` | `MARKER_WARN` | no | applyDiagnostics | OP11 diagnostics_place |
| 56 | 324 | sci | SCI_INDICATORFILLRANGE | `start` | `stop - start` | no | applyDiagnostics | OP11 diagnostics_place |
| 57 | 325 | sciStr | SCI_ANNOTATIONSETTEXT | `d.line` | `d.message` | no | applyDiagnostics | OP11 diagnostics_place |
| 58 | 326 | sci | SCI_ANNOTATIONSETSTYLE | `d.line` | `STYLE_ANNOT` | no | applyDiagnostics | OP11 diagnostics_place |
| 59 | 456 | sci | SCI_GETCURRENTPOS | `0` | `0` | yes (assigned) | saveView | OP12 view_state_save |
| 60 | 457 | sci | SCI_GETFIRSTVISIBLELINE | `0` | `0` | yes (assigned) | saveView | OP12 view_state_save |
| 61 | 468 | sci | SCI_SETDOCPOINTER | `0` | `b.docptr` | no | showBuffer | OP13 document_switch_restore_view |
| 62 | 472 | sci | SCI_GOTOPOS | `b.caret` | `0` | no | showBuffer | OP13 document_switch_restore_view |
| 63 | 473 | sci | SCI_SETFIRSTVISIBLELINE | `b.first_line` | `0` | no | showBuffer | OP13 document_switch_restore_view |
| 64 | 512 | sci | SCI_CREATEDOCUMENT | `0` | `0` | yes (assigned) | openFile | OP14 document_new_clean |
| 65 | 514 | sci | SCI_SETDOCPOINTER | `0` | `b.docptr` | no | openFile | OP14 document_new_clean |
| 66 | 517 | sci | SCI_EMPTYUNDOBUFFER | `0` | `0` | no | openFile | OP14 document_new_clean |
| 67 | 518 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | openFile | OP14 document_new_clean |
| 68 | 555 | sci | SCI_SETDOCPOINTER | `0` | `m.base_doc` | no | closeCurrent | OP15 document_close_release |
| 69 | 559 | sci | SCI_RELEASEDOCUMENT | `0` | `doc` | no | closeCurrent | OP15 document_close_release |
| 70 | 642 | sciStr | SCI_REPLACESEL | `0` | `indent` | no | autoIndent | OP30 auto_indent_insert |
| 71 | 653 | sci | SCI_MARKERGET | `line` | `0` | yes (assigned) | toggleMarker | OP22 marker_toggle |
| 72 | 655 | sci | SCI_MARKERDELETE | `line` | `marker` | no | toggleMarker | OP22 marker_toggle |
| 73 | 657 | sci | SCI_MARKERADD | `line` | `marker` | no | toggleMarker | OP22 marker_toggle |
| 74 | 664 | sci | SCI_MARKERNEXT | `from` | `markerBit(marker)` | yes (assigned) | markerLines | OP23 marker_scan |
| 75 | 699 | sci | SCI_GETLENGTH | `0` | `0` | yes (assigned) | findFrom | OP24 find_forward_wrap_select |
| 76 | 700 | sci | SCI_SETSEARCHFLAGS | `SCFIND_MATCHCASE` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 77 | 701 | sci | SCI_SETTARGETSTART | `from` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 78 | 702 | sci | SCI_SETTARGETEND | `n` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 79 | 703 | sciStr | SCI_SEARCHINTARGET | `needle.len` | `needle` | yes (assigned) | findFrom | OP24 find_forward_wrap_select |
| 80 | 705 | sci | SCI_SETTARGETSTART | `0` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 81 | 706 | sci | SCI_SETTARGETEND | `n` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 82 | 707 | sciStr | SCI_SEARCHINTARGET | `needle.len` | `needle` | yes (assigned) | findFrom | OP24 find_forward_wrap_select |
| 83 | 709 | sci | SCI_SETSEL | `pos` | `pos + needle.len` | no | findFrom | OP24 find_forward_wrap_select |
| 84 | 710 | sci | SCI_SCROLLCARET | `0` | `0` | no | findFrom | OP24 find_forward_wrap_select |
| 85 | 715 | sci | SCI_GETSELECTIONEND | `0` | `0` | yes (assigned) | findNext | OP25 find_report_line |
| 86 | 720 | sci | SCI_LINEFROMPOSITION | `pos` | `0` | yes (inside an expression) | findNext | OP25 find_report_line |
| 87 | 725 | sci | SCI_GETSELECTIONSTART | `0` | `0` | yes (assigned) | replaceOne | OP26 replace_one |
| 88 | 726 | sci | SCI_GETSELECTIONEND | `0` | `0` | yes (assigned) | replaceOne | OP26 replace_one |
| 89 | 728 | sci | SCI_SETTARGETSTART | `s0` | `0` | no | replaceOne | OP26 replace_one |
| 90 | 729 | sci | SCI_SETTARGETEND | `s1` | `0` | no | replaceOne | OP26 replace_one |
| 91 | 730 | sciStr | SCI_REPLACETARGET | `m.replace_text.len` | `m.replace_text` | no | replaceOne | OP26 replace_one |
| 92 | 731 | sci | SCI_SETSEL | `s0 + m.replace_text.len` | `s0 + m.replace_text.len` | no | replaceOne | OP26 replace_one |
| 93 | 741 | sci | SCI_GETLENGTH | `0` | `0` | yes (assigned) | replaceAll | OP27 replace_all |
| 94 | 742 | sci | SCI_SETSEARCHFLAGS | `SCFIND_MATCHCASE` | `0` | no | replaceAll | OP27 replace_all |
| 95 | 743 | sci | SCI_SETTARGETSTART | `from` | `0` | no | replaceAll | OP27 replace_all |
| 96 | 744 | sci | SCI_SETTARGETEND | `n` | `0` | no | replaceAll | OP27 replace_all |
| 97 | 745 | sciStr | SCI_SEARCHINTARGET | `m.find_text.len` | `m.find_text` | yes (assigned) | replaceAll | OP27 replace_all |
| 98 | 748 | sciStr | SCI_REPLACETARGET | `m.replace_text.len` | `m.replace_text` | no | replaceAll | OP27 replace_all |
| 99 | 797 | sci | SCI_GOTOLINE | `last` | `0` | no | paneRefresh | OP31 pane_reveal_end |
| 100 | 919 | sci | SCI_GETMODIFY | `0` | `0` | yes (assigned) | startTestsCov | OP19 save_if_dirty |
| 101 | 924 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | startTestsCov | OP19 save_if_dirty |
| 102 | 984 | sci | SCI_MARKERDELETEALL | `MARKER_COVERED` | `0` | no | coverageClear | OP28 coverage_paint |
| 103 | 985 | sci | SCI_MARKERDELETEALL | `MARKER_UNCOVERED` | `0` | no | coverageClear | OP28 coverage_paint |
| 104 | 998 | sci | SCI_MARKERADD | `f.lines.at(i) - 1` | `if(f.counts.at(i) > 0, MARKER_COVERED, MARKER_UNCOVERED)` | no | coverageApply | OP28 coverage_paint |
| 105 | 1030 | sci | SCI_GETMODIFY | `0` | `0` | yes (assigned) | runCurrentFile | OP19 save_if_dirty |
| 106 | 1035 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | runCurrentFile | OP19 save_if_dirty |
| 107 | 1070 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | reloadBuffer | OP18 reload_current_clean |
| 108 | 1078 | sci | SCI_GETDOCPOINTER | `0` | `0` | yes (assigned) | reloadBuffer | OP17 reload_hidden_document |
| 109 | 1079 | sci | SCI_SETDOCPOINTER | `0` | `hb.docptr` | no | reloadBuffer | OP17 reload_hidden_document |
| 110 | 1081 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | reloadBuffer | OP17 reload_hidden_document |
| 111 | 1082 | sci | SCI_SETDOCPOINTER | `0` | `keep` | no | reloadBuffer | OP17 reload_hidden_document |
| 112 | 1094 | sci | SCI_GETMODIFY | `0` | `0` | yes (assigned) | runTool | OP19 save_if_dirty |
| 113 | 1099 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | runTool | OP19 save_if_dirty |
| 114 | 1134 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | debugStart | OP20 mark_saved |
| 115 | 1159 | sci | SCI_MARKERDELETEALL | `MARKER_CURRENT` | `0` | no | debugEnd | OP29 debug_line_mark |
| 116 | 1172 | sci | SCI_MARKERDELETEALL | `MARKER_CURRENT` | `0` | no | showFrames | OP29 debug_line_mark |
| 117 | 1196 | sci | SCI_MARKERADD | `top.line - 1` | `MARKER_CURRENT` | no | showFrames | OP29 debug_line_mark |
| 118 | 1235 | sci | SCI_MARKERDELETEALL | `MARKER_CURRENT` | `0` | no | pollDebug | OP29 debug_line_mark |
| 119 | 1292 | sci | SCI_GETDOCPOINTER | `0` | `0` | yes (assigned) | tick | OP16 document_base_adopt |
| 120 | 1294 | sci | SCI_ADDREFDOCUMENT | `0` | `m.base_doc` | no | tick | OP16 document_base_adopt |
| 121 | 1301 | sci | SCI_CREATEDOCUMENT | `0` | `0` | yes (assigned) | tick | OP14 document_new_clean |
| 122 | 1303 | sci | SCI_SETDOCPOINTER | `0` | `bk.docptr` | no | tick | OP14 document_new_clean |
| 123 | 1306 | sci | SCI_EMPTYUNDOBUFFER | `0` | `0` | no | tick | OP14 document_new_clean |
| 124 | 1307 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | tick | OP14 document_new_clean |
| 125 | 1475 | sci | SCI_SETSAVEPOINT | `0` | `0` | no | update / Msg.save_file | OP20 mark_saved |
| 126 | 1496 | sci | SCI_GETMODIFY | `0` | `0` | yes (inside an expression) | update / Msg.close_tab | OP21 query_modified |
| 127 | 1646 | sci | SCI_GETLINECOUNT | `0` | `0` | yes (assigned) | update / Msg.goto_line | OP03 line_count_for_goto_clamp |
| 128 | 1727 | sci | SCI_MARKERNEXT | `from` | `8` | yes (assigned) | update / Msg.next_bookmark | OP23 marker_scan |
| 129 | 1729 | sci | SCI_MARKERNEXT | `0` | `8` | yes (assigned) | update / Msg.next_bookmark | OP23 marker_scan |
| 130 | 1943 | sci | SCI_GETMODIFY | `0` | `0` | yes (assigned) | view | OP21 query_modified |
| 131 | 2004 | sci | SCI_GETMODIFY | `0` | `0` | yes (inside an expression) | view | OP21 query_modified |
