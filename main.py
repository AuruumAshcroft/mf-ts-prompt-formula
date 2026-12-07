"""One-Shot TypeScript Prompt Formula entry for make.fun.

Writes one reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the text a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in one pass.
Stdlib only, deterministic, no network, no file reads outside this
repository.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer shipping [APP_NAME]: [FEATURE] "
    "in one pass. Stack: [STACK, e.g. TypeScript + Node 22 + Vitest].\n"
    "\n"
    "Rules - non-negotiable. `strict: true`. No `any`, no `as any`, no "
    "`@ts-ignore`, no `@ts-expect-error`. Every function has typed params "
    "and a typed return. Errors are typed: every failure path returns a "
    "typed error or throws a named error class. No silent catch, no "
    "swallowed errors. Vitest tests cover every public function, edge "
    "cases, error paths; no untested export ships.\n"
    "\n"
    "Gate - `tsc --noEmit`, ESLint, and Prettier must all pass. A red "
    "gate blocks shipping, no exceptions.\n"
    "\n"
    "Verify - build, test, lint, typecheck. On any failure, fix the root "
    "cause, not the test, and re-run the WHOLE loop; never ship on a "
    "partial pass. Before calling "
    "it shipped, show proof: test summary (x/y passed), clean "
    "`tsc --noEmit` output, and [COMMANDS] to run [APP_NAME].\n"
    "\n"
    "Reuse - fill in [APP_NAME], [FEATURE], [STACK], and [COMMANDS] for "
    "any project."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
