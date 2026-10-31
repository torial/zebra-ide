# Brief 18: the editor the Zebra IDE actually asks for, as data

## Goal

The Zebra IDE (`zebra_ide_src.zip` beside this brief: `src/ide.zbr` and its siblings,
Zebra source) drives a Scintilla editor control through one hatch, `ed.sci(msg, w, l)`,
about 130 call sites. An epic (parked) would rebuild the IDE on vlang/ui2, whose own code
editor is not Scintilla, so the first question is what the IDE asks of its editor: which
messages, in which groupings, with which guarantees. Derive that spec from the call sites,
as data a port can be checked against, with no port attempted.

## What is known

- The hatch: `ed.sci(SCI_xxx, wparam, lparam)` in `src/ide.zbr`; the message names are
  Scintilla's (SCI_SETTEXT, SCI_GOTOLINE, SCI_MARKERADD, ...). Some sites read the result
  (a position, a length, a line), most set state. `src/ide_gui_libui_ng/` is the host
  shell (libui-ng), `src/ide_gui_tui/` a terminal shell; `src/buffers.zbr`, `lsp.zbr`,
  `dap.zbr`, `gates.zbr`, `keys.zbr` are the layers the epic keeps.
- Two feasibility readings exist (not in the zip; their conclusions): ui2's code editor
  renders right on Windows under its custom renderer and wrongly under the native EDIT
  path (LF files as one paragraph, no colour runs); a from-scratch editor layer beats a
  staged port by about a month; the imperative 85-function contract fights ui2's
  declarative model. This brief produces the contract itself.
- Zebra's syntax is Python-shaped (`def`, `class`, `cue init`, `capture var` closures);
  reading it needs no compiler. The zip has no build step for this brief.

## The work

1. Enumerate every `sci(` site: file, line, message, how `w` and `l` are used, whether the
   result is read, and the function it sits in (the IDE feature it serves: open, save,
   find, go-to, markers for diagnostics and breakpoints, folding, styling, selection,
   undo, read-only, zoom, ...).
2. Group the sites into editor operations (an operation is what one feature needs as a
   unit: "set the text and mark it clean", "place N markers of kind K on lines", "scroll
   line L into view and put the caret there"). Count messages per operation.
3. For each operation write the contract: inputs, the state it reads, the state it leaves,
   what must hold afterwards (the caret is visible, the undo stack is cut, ...), and what
   Scintilla does for free that an editor layer must do itself (line endings, UTF-8
   positions versus characters, the style number to colour mapping).
4. Classify every operation against three editor backends: Scintilla (as is), ui2's
   `code_editor` (read its API from vlang/ui2 master: what exists, what is missing, what
   is close), and a plain text buffer with no view (what the IDE could run headless).
5. Sort the operations by the number of call sites and by the features that die without
   them; name the ten the port must have on day one.

## Acceptance

- A table of every site (the data), a table of operations with their contracts, and the
  three-backend classification, as Markdown and as JSON (`sites.json`, `operations.json`)
  in the page's bundle.
- The counts reconcile: every site appears in exactly one operation.
- Three places where the IDE depends on a Scintilla behaviour it never states (a default
  it relies on, an ordering, a side effect), each with the site that shows it.

## Environment and rules

- Linux x86-64 sandbox; the zip beside this brief is the whole input; vlang/ui2 master for
  the `code_editor` API (clone it, read `ui/code_editor*.v` or wherever it lives: say
  where). No branch, no patch, no PR; the output is the page and its data files.

## Deliverable

One page: summary (counts: sites, messages, operations); the operations with contracts;
the classification; the ten day-one operations; the three unstated dependencies; data
files attached; separate problems found (an IDE call that looks wrong, a message used
with the wrong parameter order, a feature with no site).
