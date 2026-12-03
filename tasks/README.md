# Tasks

One file per task: `T<nn>-<slug>.md`, numbered in order (T01, T02 and so on). A task is one piece of work. Bigger outcomes are goals.

**Front matter:** `id`, `title`, `status`, `due` (YYYY-MM-DD, blank if none), `due_note` (free text when there's no hard date), `owner`, `goal` (the goal it serves, if any), `created`, `updated`.

**Status:** `not-started`, `in-progress`, `waiting` (on someone else), `done`, `dropped`.

**Body:** what needs doing and why, then a `## Log` with one dated line per change. Claude adds the log lines; you don't have to.
