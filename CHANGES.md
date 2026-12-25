# Change Log

## Unreleased

<!-- PR authors:
     Please include the PR number in the changelog entry, not the issue number -->

### Highlights

<!-- Include any especially major or disruptive changes here -->

- Drop runtime support for Python 3.10 ([ref])
- Build Python 3.15 wheels ([ref])

### Stable style

<!-- Changes that affect Black's stable style -->

- Fix `# fmt: skip` on a semicolon-separated body on its own line, such as `if x:` ...
  `a; b  # fmt: skip`, joining the body to the header line or crashing ([ref])
- Fix crash for a `...` body under a `def`, `async def` or `class` header that is left
  unformatted by `# fmt: skip` or `--line-ranges` ([ref])
- Remove the extra blank lines at the end of a file when the selected `--line-ranges`
  reaches its last line, matching a full-file run ([ref])
- Fix `# fmt: skip` being ignored, or the comment being duplicated on every run, when
  the same comment also contains `# fmt: off` or `# yapf: disable`, like
  `# yapf: disable  # fmt: skip` ([ref])
- Fix `# fmt: skip` on the last line of a multi-line conditional expression in a
  collection, like `a` ... `if c else d,  # fmt: skip`, producing invalid code ([ref])
- Preserve trailing blank lines at EOF in unclosed `# fmt: off` blocks ([ref])
- Fix crash when removing parentheses would combine two `# type: ignore` comments onto
  one line ([ref])
- Fix crash when `# fmt: skip` follows the closing bracket of a multi-line call or
  subscript that isn't the last element of a collection or argument list ([ref])
- Normalize hex codes in unicode escape sequences in f-strings ([ref])
- Fix crash when `# fmt: skip` is on several one-line clauses of a statement with
  semicolon-separated bodies, like `if x: a; b  # fmt: skip` ...
  `else: a; b  # fmt: skip` ([ref])
- Fix `--stdin` output ending in `\r\r\n` instead of `\r\n` when the input uses CRLF
  line endings and does not end with a newline, e.g. a notebook piped to `black -`
  ([ref])
- Fix `async def`, `async for` and `async with` statements being dropped from the output
  when a comment-only `# fmt: off` / `# fmt: on` block comes right before them ([ref])
- Fix crash when `# fmt: skip` on an opening bracket is followed by more code after the
  closing bracket, such as `x = [  # fmt: skip` ... `] + [3]` ([ref])
- Fix a parenthesized lambda being turned into a tuple when a standalone comment sits in
  one of its parameter defaults ([ref])
- Fix crash when `# fmt: skip` follows the closing parenthesis of a multi-line `from`
  import and another statement on the same line, such as `); import c  # fmt: skip`
  ([ref])
- Fix `--skip-magic-trailing-comma` dropping the trailing comma from a split one-element
  subscript (`a[x,]`) used as a lambda parameter default ([ref])
- Fix crash on bytes literals containing `\u`, `\U` or `\N{...}`, which are not escape
  sequences in bytes and were changed by the escape normalization ([ref])
- Fix a parenthesized lambda being turned into a tuple when a standalone comment sits
  between `lambda` and its parameters ([ref])
- Fix crash on `# fmt: skip` after a one-line compound statement whose
  semicolon-separated body starts with a bare name, such as `if x: a; b` ([ref])
- Keep comments at the end of a `# fmt: off` region inside brackets unchanged, instead
  of moving a trailing comment to its own line or re-indenting them ([ref])
- Fix crash when `# fmt: skip` is on an opening bracket and a conditional expression
  continues after the closing bracket, such as `x = (  # fmt: skip` ... `) if c else d`
  ([ref])
- Fix unstable formatting when a comment-only `# fmt: off` / `# fmt: on` block comes
  right before an assignment to a tuple, like `a, b = c` ([ref])
- Fix a compound statement header right after a comment-only `# fmt: off` / `# fmt: on`
  block being merged into the `# fmt: on` comment when the header has `# fmt: skip` or
  is outside the selected `--line-ranges` ([ref])
- Fix crash when a compound statement header with `# fmt: skip` contains a bracket that
  has its own `# fmt: skip` on the opening line ([ref], [ref], [ref])
- Fix unstable formatting of a call with an inline comment after an argument when its
  last argument is an implicitly concatenated string ([ref])
- Keep the empty lines before a comment outside the requested `--line-ranges` instead of
  capping them ([ref])
- Fix a `# fmt: skip` comment on a line of its own after a blank line skipping the
  statement above it, which removed or added blank lines and could crash with "produced
  different code on the second pass" ([ref])
- Fix crash on an assignment whose target is split over lines inside redundant
  parentheses and doesn't fit on one line with the value, such as `(a.b(c)` ...
  `.d[e]) = f` ([ref], [ref], [ref])
- Fix crash when `# fmt: skip` is on an opening bracket that starts an operand of a
  longer expression after `with` or `yield` ([ref])
- Fix crash on a method chain with multiple `# type: ignore` comments when another
  comment sits between them, which put a `# type: ignore` after the other comment on one
  line, where it no longer applies ([ref])
- Fix crash when a comment and a `# type: ignore` from the next line are joined onto one
  line and ensure the `# type: ignore` comes first ([ref])
- Fix crash on consecutive statements that each have `# fmt: skip` on an opening bracket
  ([ref])
- Fix a Jupyter notebook magic in an annotated assignment (for example
  `files: list[str] = !ls`) being replaced with the `get_ipython()` call that IPython
  runs it as ([ref])
- Fix crash when a class header with `# fmt: skip` also has a `# fmt: skip` after its
  last base or keyword argument, such as `B,  # fmt: skip` ... `):  # fmt: skip` ([ref])
- Fix `--line-ranges` crashing with an internal error, or changing lines outside the
  ranges, when an `if`, `for`, `while` or `try` statement has a clause with its body on
  the same line, such as `else: return` ([ref])
- Fix IPython help syntax after an object (`obj?`), wildcard searches (`np.*load*?`) and
  pasted `>>>` prompts being rewritten in Jupyter notebooks. Cells with IPython syntax
  that can't be put back as written are now left unchanged ([ref])
- Fix crash when `# fmt: skip` is on the closing bracket of a `# fmt: off` region that
  ends in a comment ([ref])
- Fix crash on an indented `# fmt: off` in the expression of an f-string field with `=`
  or of a t-string field ([ref])
- Keep a line holding only a backslash after a backslash continuation as written in
  `# fmt: off` regions, `# fmt: skip` lines, lines outside `--line-ranges` and f-string
  or t-string fields, instead of crashing or dropping it ([ref])
- Fix crash when a `# fmt: off` inside brackets comes right before the trailing comma or
  the rest of the last item ([ref])
- Fix a Jupyter notebook failing to format when one of its cells can't be tokenized,
  such as a cell with an unclosed bracket or a shell command like
  `!find . -exec rm {} \;`. These cells are now left unchanged ([ref])
- Fix `--line-ranges` producing invalid code when stacked decorators outside the
  selected lines are indented with 2 spaces or tabs ([ref])

### Preview style

<!-- Changes that affect Black's preview style -->

- Keep the optional parentheses around an assignment's right-hand side when removing
  them would produce a first line longer than the line length and the expression
  contains standalone comments ([ref], [ref])
- Retain user-written parens around `in` clauses of comprehensions if they have
  delimiters ([ref])
- Fix crash when `# fmt: skip` is on the opening bracket of a collection used as a
  binary operand and the expression is split at a short line length ([ref])
- Remove redundant parentheses around simple top-level expressions ([ref])
- Merge adjacent short raw string literals with matching prefixes and quotation marks
  when using the unstable `string_processing` feature ([ref])
- Format long binary operations between collection displays symmetrically when both
  operands fit on their own delimiter-split line ([ref])
- Remove redundant parentheses in subscripts and indexing operators ([ref])
- Fix unstable formatting when an unpacking target's redundant parentheses are split
  across lines ([ref])
- Remove redundant parentheses around lists and list comprehensions ([ref])
- Remove redundant parentheses around operands in comparison expressions ([ref], [ref])
- Avoid adding redundant parentheses around unsplittable strings when string processing
  is enabled ([ref])
- Fix unstable formatting of a call whose sole argument is a generator in redundant
  parentheses, e.g. with `--skip-magic-trailing-comma` ([ref])
- Don't remove the parentheses around an implicitly concatenated string in a function
  argument default value when they are needed to keep the line within the line length
  limit ([ref])
- Don't remove the parentheses around an implicitly concatenated string with a trailer
  such as `.format(...)` used as a comparison operand when they are needed to keep the
  line within the line length limit in the unstable `string_processing` feature ([ref])
- Put each string literal of an implicit string concatenation on its own line inside the
  surrounding brackets when the literal ends with a newline, instead of joining them
  onto a single line ([ref])
- Split long strings after overloaded binary and augmented assignment operators,
  including middle operands of operator chains, in the unstable `string_processing`
  feature ([ref])
- Fix the unstable `string_processing` feature crashing on strings in lists, tuples and
  sets when the line length is very small or the code is deeply nested, by not wrapping
  them in parentheses when the wrapped line would still be too long ([ref])
- Don't add or remove parens around long dict values unless they have delimiters ([ref])
- Correctly indent `# fmt: off` comments inside brackets, such as function calls, and
  fix a crash when one comes right before a lone name, number or string ([ref])
- Remove redundant parentheses around a `yield` of a tuple, such as `(yield a, b)`
  ([ref])
- Add parentheses around one-item sequence patterns in `case` statements, such as
  `case x,:` ([ref])
- Keep parentheses around a walrus in a subscript (for example `x[(y := f())]`) when
  targeting Python 3.9 or older ([ref])

### Configuration

<!-- Changes to how Black can be configured -->

- Stop disregarding leading blank lines, which shifted the lines selected by
  `--line-ranges`, reported the wrong line number in parse errors, and removed form
  feeds on the first line ([ref])
- Enable the cache when using `--diff` to skip unmodified files and record unmodified
  files as well-formatted ([ref])
- Respect `--skip-source-first-line` when formatting code passed through stdin ([ref])
- Emit a clear error instead of a confusing `OSError: AF_UNIX path too long` traceback
  when running `--diff` in environments where the temporary directory path is too long
  ([ref])
- Treat an unreadable cache file as a cache miss instead of failing the formatting run
  with a "cannot format" error ([ref])

- Reject non-positive `--line-length` values on the command line and in `pyproject.toml`
  instead of silently formatting with them ([ref])

### Packaging

<!-- Changes to how Black is packaged, such as dependency requirements -->

### Parser

<!-- Changes to the parser or to version autodetection -->

- Fix parsing of unpacking in a generator expression passed as the only argument to a
  call, such as `sum(*x for x in y)` (PEP 798) ([ref])

### Performance

<!-- Changes that improve Black's performance. -->

- Format each Jupyter notebook cell once instead of twice, and skip the safety checks
  for cells that are already formatted, making `--check` on formatted notebooks about 3x
  faster ([ref])
- Skip the regular expressions in string quote normalization when a string has no
  backslash and no quote character to escape ([ref])

### Output

<!-- Changes to Black's terminal output and error messages -->

- Emit a warning when an explicitly supplied source directory is the filesystem root
  ([ref])

- Write the content of a file passed through stdin that is excluded with
  `--force-exclude` back unchanged, retaining line endings and non-UTF-8 files ([ref])
- Fix `--check` passing when formatting multiple files is interrupted with Ctrl+C or
  SIGTERM. The run is now reported as aborted and exits with code 1 ([ref])

### _Blackd_

<!-- Changes to Blackd -->

- Preserve non-ASCII source in the Python client when a custom `Content-Type` declares a
  non-UTF-8 charset ([ref])
- Return HTTP 400 for an unknown request charset or input that cannot be decoded using
  the requested charset, instead of HTTP 500 ([ref])
- Keep the first line skipped with `X-Skip-Source-First-Line` inside the patch returned
  for a `X-Diff` request, instead of prepending it as raw text in front of the diff
  ([ref])
- Fix blackd startup on Windows with more than 61 logical CPUs ([ref])

### Integrations

<!-- For example, Docker, GitHub Actions, pre-commit, editors -->

- Fix the GitHub Action picking up `venv.py` from the local repository ([ref])

### Documentation

<!-- Major changes to documentation and policies.
     Small docs changes don't need a changelog entry. -->

- Expand the guide for introducing Black to an existing project with rollout and
  active-branch guidance ([ref])

## Version 26.10.1

### Highlights

This release fixes a security issue in Black's bundled GitHub Action. Repositories that
use the action are encouraged to update to the latest version of Black immediately. This
update is received automatically when using `psf/black@stable`, and is independent of
the version of Black installed by the action.

When the GitHub Action reads version specifiers from `tool.black.required-version`, it
now only accepts released versions of Black, as it already did for `black` requirements
in dependency lists. Other values, such as URL references, are now rejected. This issue
has been registered as `GHSA-cg8m-r9f2-5wm2`; a CVE identifier is pending.

### Stable style

- Fix a long Jupyter notebook assignment magic (for example `x = !ls -la`) being wrapped
  in parentheses, which IPython can no longer run; such cells are now left unchanged
  ([ref])
- Keep repeated lines outside the selected `--line-ranges` unchanged ([ref])
- Fix `--line-ranges` formatting lines that follow a statement when formatting joins or
  re-indents that statement ([ref])
- Fix `--line-ranges` crashing with an internal error when an unselected statement has a
  `# fmt: skip` comment on the last line before a closing bracket ([ref])
- Prevent moving an encoding declaration (for example `# -*- coding: latin-1 -*-`) onto
  the first two lines of a file ([ref])
- Fix adding an extra trailing blank line inside a multi-line module docstring when its
  last line is near the line length limit ([ref])
- Preserve blank lines between imports and unselected statements when using
  `--line-ranges`, and ensure a blank line is added between an unselected import and a
  newly formatted statement ([ref], [ref])
- Keep the parentheses around a walrus that is the only item in a set (for example
  `{(x := f())}`) when targeting Python 3.9 or older, since Python 3.8 and 3.9.0 can't
  parse it without them ([ref])

### Preview style

- Do not split short expressions on delimiters (such as binary operators, comparisons,
  or comprehensions) inside brackets when preceded by a standalone comment ([ref])
- Fix the unstable `string_processing` feature removing backslash-newline sequences from
  raw strings, which changed their value ([ref])
- Avoid adding unnecessary parentheses around unbreakable right-hand side expressions in
  assignments (such as annotated assignments or subscript targets) ([ref])
- Parenthesize expressions with parameter comments when they exceed the line length
  under `--preview` ([ref])
- Fix `wrap_long_dict_values_in_parens` dropping the parentheses around a right-hand
  side that contains a dictionary, leaving a line over the length limit ([ref])
- Fix the unstable `string_processing` feature adding a space after `*` or `**` in a PEP
  695 type parameter (`* Ts = ...`) when it splits a string in the parameter's default
  ([ref])
- Avoid unnecessary line splits of trailers (such as indexing/subscripts) when an
  earlier bracket split exceeds the line length only due to a trailing comment ([ref])

### Configuration

- Add `--cache-dir` to configure the cache directory from the command line ([ref])
- Don't cache a file as formatted after formatting or checking it with `--line-ranges`,
  which made a later full `black --check` pass and `black` skip the unformatted lines
  ([ref])
- Respect a `.gitignore` that starts with a UTF-8 byte order mark. The mark became part
  of the first pattern, so that pattern never matched and Black formatted files that git
  ignores ([ref])

### Performance

- Avoid quadratic runtime when splitting very long lines with many trailing bracket
  pairs (such as consecutive subscripts) ([ref])

### Integrations

- Fix the GitHub Action crashing on dependency-group includes when `use_pyproject` is
  enabled ([ref])
- When the GitHub Action reads version specifiers from `tool.black.required-version`, it
  now only accepts released versions of Black, as it already did for `black`
  requirements in dependency lists. Other values, such as URL references, are now
  rejected. ([ref])

## Version 26.10.0

### Stable style

- `--line-ranges` no longer inserts an empty line after a docstring when the range
  covers only the docstring itself ([ref])
- Fix `# fmt: skip` on a bracketed ternary turning the surrounding tuple into a call
  ([ref])
- Fix crash when `# fmt: skip` is placed on a one-line function or class with PEP 695
  type parameters ([ref])
- Fix an inline comment after the closing bracket of optional parentheses being moved
  inside the parentheses when the parenthesized expression contains own-line comments
  ([ref])
- Fix unparseable output when `# fmt: skip` is placed on a bracket of an `if`, `while`,
  `for`, or `with` header ([ref], [ref])
- Fix crash when formatting parenthesized expressions with multiple inline comments and
  `# fmt: skip` ([ref])
- Fix parsing Jupyter notebook assignment magics when non-ASCII characters appear
  earlier on the line ([ref])
- Preserve blank lines that come immediately before a `# fmt: on` comment ([ref])
- Keep the parentheses around the target of an annotated assignment (e.g.
  `(x): int = 5`), which prevent CPython from including the name in `__annotations__`
  ([ref])
- Stop treating a t-string in docstring position as a docstring (e.g. `t"  spam  "` as
  the first statement of a module, class or function) ([ref])
- Fix unparseable output for a t-string whose replacement field contains a quote (e.g.
  `t'\'{a["b"]}\''`) ([ref])
- Fix unparseable output for a triple-quoted string whose body ends in an
  already-escaped double quote (e.g. `'''\'''\"'''`) ([ref])
- Fix `--skip-magic-trailing-comma` dropping the trailing comma from a split
  single-element tuple used as a lambda parameter default ([ref])
- Fix unstable formatting when an inline comment sits on optional parentheses (e.g. a
  parenthesized assert message) ([ref])
- Fix `--skip-magic-trailing-comma` dropping the trailing comma of a one-element
  subscript (`a[x,]`) when the line is long enough to be split and contains a power
  operator ([ref])
- Fix crash when a standalone comment sits between tokens of a comprehension or lambda
  ([ref])
- Fix inline comments on a bracket inside a comprehension being dropped ([ref])
- Respect the magic trailing comma in a PEP 695 type parameter list containing a
  `*TypeVarTuple` or `**ParamSpec` ([ref])
- Fix crash when a comment-only `# fmt: off`/`# fmt: on` block is followed by a `with`
  statement after another standalone comment ([ref])
- Fix a crash when splitting `case case if ...` match patterns at very small line
  lengths ([ref])
- Fix multiline docstring indentation when leading tabs are used inside indented
  docstrings ([ref])
- Respect `# fmt: skip` on a line that opens a bracket (e.g.
  `from x import (  # fmt: skip`) when a standalone comment is among the bracket's
  contents ([ref])
- Fix an AST safety error when separate `# type: ignore` comments in a parenthesized
  attribute chain were merged onto one physical line ([ref])
- Preserve comments and blank lines outside requested ranges when formatting with
  `--line-ranges` ([ref])
- Fix crash when `# fmt: skip` is used on one-line `async def`, `async with`, and
  `async for` statements containing a semicolon ([ref])
- Stop converting form feeds or other similar characters in docstrings into newlines
  ([ref])
- Fix `--skip-source-first-line` turning the skipped line's CRLF ending into `\r\r\n`
  when reformatting a file with CRLF line endings ([ref])

### Preview style

#### New preview features

- Add missing blank lines after classes whose last method has an ellipsis body ([ref])
- Split only the brackets holding a magic trailing comma when more trailers follow them
  (e.g. stop splitting inside the `[2]` of `[1,][2](3)`) ([ref])
- Keep dictionary keys containing operators together on one line when the value can be
  wrapped onto a new line instead ([ref])
- Remove redundant parentheses around individual variables in unpacking targets (e.g.
  `for (x), (y) in points:` becomes `for x, y in points:`) ([ref])
- Normalize uppercase `T` prefixes on t-strings to lowercase ([ref])
- Remove redundant parentheses around generator expressions ([ref], [ref])
- Preserve two blank lines before a top-level class starting inside a `# fmt: off` block
  after an import ([ref])
- Fix unnecessary parentheses around short right-hand expressions in indexed assignments
  (e.g. `x[key] = expr`) ([ref])
- Parenthesize tuple expressions in `yield` statements for consistency with function
  calls and returns ([ref])
- Stop splitting between a variable and its operator (`not in`, `==`, `is`, ...) when
  the right-hand side is a bracketed expression, and instead split inside the brackets
  ([ref])
- In `.pyi` stub files, enforce a blank line after a function or method that has a
  docstring-only body when another comment or statement follows it ([ref])

#### Updates to existing preview features

- Fix crash in stub files when `# fmt: skip` is placed on a function in a group of
  same-name decorated functions (e.g. `@overload`s or a property setter) ([ref])
- Keep the parentheses around a lambda used as the iterable of a comprehension (e.g.
  `[x for x in (lambda: 0) if x]`) ([ref], [ref])

#### Updates to existing unstable features

- Do not treat multi-line expressions with merged strings and trailing `# type: ignore`
  comments as single-line unsplittable expressions ([ref])
- Fix duplicated inline comment when stripping the parentheses around a string or
  merging a backslash-continued string on the same line ([ref])
- Split long stringified return annotations even when the function has parameters
  ([ref])
- Don't hug brackets when doing so would join two `# type: ignore` comments onto one
  line ([ref])
- Fix a crash when `# type: ignore` is lost during formatting of a long parenthesized
  string ([ref])
- Fix only the first part of an implicitly concatenated unmergeable string (e.g.
  `r"..." r"..."`) being wrapped in parentheses ([ref])

### Configuration

- Add support for `NO_COLOR` environment variable to disable ANSI output ([ref])
- Remove spurious target version warning when runtime version is included in a
  `--target-version` flag ([ref])
- Fix `--force-exclude` not excluding files whose path contains `..` (e.g.
  `black ../generated/file.py` run from a subdirectory) ([ref])
- Fall back to the default configuration, with a warning, when the given sources share
  no common project root (e.g. they are on different drives on Windows) instead of
  crashing ([ref])
- Fix loading a stale cached `pyproject.toml` path when `--code` is used from different
  working directories in the same process ([ref])
- Add validation for `--line-ranges` values ([ref])
- Ignore empty cache files instead of raising an `EOFError` ([ref])
- Reject non-string `include` and `force-exclude` values in `pyproject.toml` ([ref])
- Validate `BLACK_NUM_WORKERS` values and report invalid values as usage errors instead
  of crashing ([ref])
- Ignore permission errors when reading cache ([ref])

### Packaging

- Reduce the size of Linux standalone binaries by stripping debug symbols during the
  PyInstaller release build ([ref])
- Black is now released using GitHub
  [Immutable Releases](https://docs.github.com/code-security/concepts/supply-chain-security/immutable-releases)
  ([ref])

### Performance

- Fix superlinear runtime growth with the number of input files ([ref])
- Improve performance on strings containing many consecutive backslashes ([ref])
- Improve performance on files with many `# fmt: skip`/`# fmt: off`/`# fmt: on` comments
  ([ref], [ref], [ref])
- Improve performance on long calls and collections ([ref])
- Improve performance on multiline strings inside large collections (e.g. a dict literal
  with triple-quoted strings as values) ([ref])
- Improve performance on files with many soft keywords (e.g. `match`/`case` blocks)
  ([ref])
- Improve performance on long semicolon-separated statements (in the stable style) and
  large dict literals (in `--preview`) ([ref])
- Improve performance of `--line-ranges` on files with many sibling blocks (a long
  `if`/`elif` chain, a `match` with many cases, or many top-level definitions) ([ref])
- Improve performance on deeply nested bracketed expressions ([ref], [ref])
- Improve performance on lists and subscripts holding one long expression without
  operators (e.g. a long run of implicitly concatenated strings inside `[]`) ([ref])
- Improve performance on deeply chained operations (e.g. a long `a ** b ** c ** ...`
  chain) ([ref])
- Improve performance on long `if`/`elif` chains and other compound statements with many
  clauses ([ref])
- Improve performance of `string_processing`:
  - when merging implicitly concatenated f-strings containing long string literals
    ([ref])
  - when merging long implicitly concatenated strings ([ref], [ref])
  - when rewriting large nodes (e.g. `"%s ..." % (a, b, c, ...)`) ([ref], [ref], [ref])
  - when splitting long string literals ([ref])

### Output

- Report parser failures using editor-friendly `path:line:column` locations ([ref])
- Fix crash when writing formatted code or diffs to a `sys.stdout` that has no `buffer`
  attribute (e.g. in Jupyter notebooks) ([ref])
- Report parse failures on Black's own output as internal errors ([ref])

### _Blackd_

- Return HTTP 400 instead of 500 when the `X-Python-Variant` header is empty or has an
  empty entry (e.g. a trailing comma) ([ref])
- Allow optional whitespace around comma-separated versions and `pyi` in the
  `X-Python-Variant` header ([ref])

### Integrations

- Remove unused `migrate-black` script ([ref])
- Support PEP 440 version specifiers in `tool.black.required-version` for the GitHub
  Action ([ref])
- Add outputs (`is_formatted`, `change_count`, `same_count`, `failure_count`) to GitHub
  Action runs ([ref])

### Documentation

- Document `vim-python-pep8-indent`, which provides an `indentexpr` for Black-style
  insert-mode indentation ([ref])

## Version 26.5.1

### Stable style

- Fix unstable formatting of annotated assignments whose subscript annotation contains
  an inline comment (e.g. `x: list[  # pyright: ignore[...]`) ([ref])
- Preserve inline comments (including `# type: ignore`) immediately before a
  `# fmt: skip` line, avoiding AST equivalence failures ([ref])

### Packaging

- Correct the version in the published executables ([ref])

### Documentation

- Add Neovim integration guide covering conform.nvim, ALE, and simple command approaches
  ([ref])

## Version 26.5.0

### Highlights

- Add support for unpacking in comprehensions (PEP 798) and for lazy imports (PEP 810),
  both new syntactic features in Python 3.15 ([ref])
- Python 3.15 is now supported. Compiled wheels are not yet provided for Python 3.15, so
  performance may be slower than on existing Python versions. Wheels will be provided
  once Python 3.15 is later in its release cycle. ([ref])

### Stable style

- Fix `# fmt: skip` being ignored in nested `if` expressions with parenthesized `in`
  clauses ([ref])
- Add syntactic support for Python 3.15 ([ref])
- Fix crash when an f-string follows a `# fmt: off` comment inside brackets ([ref])
- Preserve multiline compound statement headers when `# fmt: skip` is placed on the
  colon line ([ref])

### Preview style

- Improve heuristics around whether blank lines should appear before, within and after
  groups of same-name decorated functions (such as `@overload` groups) in `.pyi` stub
  files ([ref])
- Fix blank lines being removed between a function and a decorated class in `.pyi` stub
  files ([ref])
- Prevent string merger from creating unsplittable long lines when a pragma comment
  (e.g. `# type: ignore`) follows the closing bracket ([ref])

### Packaging

- Run CI on 3.15 ([ref])

### Output

- Improve parse error readability by showing multi-line output with an error pointer.
  ([ref])
- Add `SourceASTParseError` to distinguish source parse failures from internal safety
  errors, improving error reporting when Black's lenient parser accepts input that
  `ast.parse()` rejects ([ref])

### _Blackd_

- Return HTTP 400 (Bad Request) for source parse failures instead of HTTP 500, keeping
  HTTP 500 only for genuine internal safety errors ([ref])

### Integrations

- Added documentation for doctest formatting tools and updated the integrations index to
  match ([ref])

### Documentation

- Use "Version X.Y.Z" headings in changelog for stable permalink anchors on ReadTheDocs
  ([ref])
- Note in the editor integrations that the SublimeText `sublack` plugin is archived and
  unmaintained ([ref])

## Version 26.3.1

### Stable style

- Prevent Jupyter notebook magic masking collisions from corrupting cells by using
  exact-length placeholders for short magics and aborting if a placeholder can no longer
  be unmasked safely ([ref])

### Configuration

- Always hash cache filename components derived from `--python-cell-magics` so custom
  magic names cannot affect cache paths ([ref])

### _Blackd_

- Disable browser-originated requests by default, add configurable origin allowlisting
  and request body limits, and bound executor submissions to improve backpressure
  ([ref])

## Version 26.3.0

### Stable style

- Don't double-decode input, causing non-UTF-8 files to be corrupted ([ref])
- Fix crash on standalone comment in lambda default arguments ([ref])
- Preserve parentheses when `# type: ignore` comments would be merged with other
  comments on the same line, preventing AST equivalence failures ([ref])

### Preview style

- Fix bug where `if` guards in `case` blocks were incorrectly split when the pattern had
  a trailing comma ([ref])
- Fix `string_processing` crashing on unassigned long string literals with trailing
  commas (one-item tuples) ([ref])
- Simplify implementation of the power operator "hugging" logic ([ref])

### Packaging

- Fix shutdown errors in PyInstaller builds on macOS by disabling multiprocessing in
  frozen environments ([ref])

### Performance

- Introduce winloop for windows as an alternative to uvloop ([ref])
- Remove deprecated function `uvloop.install()` in favor of `uvloop.new_event_loop()`
  ([ref])
- Rename `maybe_install_uvloop` function to `maybe_use_uvloop` to simplify loop
  installation and creation of either a uvloop/winloop eventloop or default eventloop
  ([ref])

### Output

- Emit a clear warning when the target Python version is newer than the running Python
  version, since AST safety checks cannot parse newer syntax. Also replace the
  misleading "INTERNAL ERROR" message with an actionable error explaining the version
  mismatch ([ref])

### _Blackd_

- Introduce winloop to be used when windows in use which enables blackd to run faster on
  windows when winloop is installed. ([ref])

### Integrations

- Remove unused gallery script ([ref])
- Harden parsing of `black` requirements in the GitHub Action when `use_pyproject` is
  enabled so that only version specifiers are accepted and direct references such as
  `black @ https://...` are rejected. Users should upgrade to the latest version of the
  action as soon as possible. This update is received automatically when using
  `psf/black@stable`, and is independent of the version of Black installed by the
  action. ([ref])

### Documentation

- Expand preview style documentation with detailed examples for `wrap_comprehension_in`,
  `simplify_power_operator_hugging`, and `wrap_long_dict_values_in_parens` features
  ([ref])
- Add detailed documentation for formatting Jupyter Notebooks ([ref])

## Version 26.1.0

### Highlights

Introduces the 2026 stable style ([ref]), stabilizing the following changes:

- `always_one_newline_after_import`: Always force one blank line after import
  statements, except when the line after the import is a comment or an import statement
  ([ref])
- `fix_fmt_skip_in_one_liners`: Fix `# fmt: skip` behavior on one-liner declarations,
  such as `def foo(): return "mock" # fmt: skip`, where previously the declaration would
  have been incorrectly collapsed ([ref])
- `fix_module_docstring_detection`: Fix module docstrings being treated as normal
  strings if preceded by comments ([ref])
- `fix_type_expansion_split`: Fix type expansions split in generic functions ([ref])
- `multiline_string_handling`: Make expressions involving multiline strings more compact
  ([ref])
- `normalize_cr_newlines`: Add `\r` style newlines to the potential newlines to
  normalize file newlines both from and to ([ref])
- `remove_parens_around_except_types`: Remove parentheses around multiple exception
  types in `except` and `except*` without `as` ([ref])
- `remove_parens_from_assignment_lhs`: Remove unnecessary parentheses from the left-hand
  side of assignments while preserving magic trailing commas and intentional multiline
  formatting ([ref])
- `standardize_type_comments`: Format type comments which have zero or more spaces
  between `#` and `type:` or between `type:` and value to `# type: (value)` ([ref])

The following change was not in any previous stable release:

- Regenerated the `_width_table.py` and added tests for the Khmer language ([ref])

This release also bumps `pathspec` to v1 and fixes inconsistencies with Git's
`.gitignore` logic ([ref]). Now, files will be ignored if a pattern matches them, even
if the parent directory is directly unignored. For example, Black would previously
format `exclude/not_this/foo.py` with this `.gitignore`:

```
exclude/
!exclude/not_this/
```

Now, `exclude/not_this/foo.py` will remain ignored. To ensure `exclude/not_this/` and
all of its children are included in formatting (and in Git), use this `.gitignore`:

```
*/exclude/*
!*/exclude/not_this/
```

This new behavior matches Git. The leading `*/` are only necessary if you wish to ignore
matching subdirectories (like the previous behavior did), and not just matching root
directories.

### Output

- Explicitly shutdown the multiprocessing manager when run in diff mode too ([ref])

### Integrations

- Upgraded PyPI upload workflow to use Trusted Publishing ([ref])

## Version 25.12.0

### Highlights

- Black no longer supports running with Python 3.9 ([ref])

### Stable style

- Fix bug where comments preceding `# fmt: off`/`# fmt: on` blocks were incorrectly
  removed, particularly affecting Jupytext's `# %% [markdown]` comments ([ref])
- Fix crash when multiple `# fmt: skip` comments are used in a multi-part if-clause, on
  string literals, or on dictionary entries with long lines ([ref])
- Fix possible crash when `fmt: ` directives aren't on the top level ([ref])

### Preview style

- Fix `fmt: skip` skipping the line after instead of the line it's on ([ref])
- Remove unnecessary parentheses from the left-hand side of assignments while preserving
  magic trailing commas and intentional multiline formatting ([ref])
- Fix `fix_fmt_skip_in_one_liners` crashing on `with` statements ([ref])
- Fix `fix_fmt_skip_in_one_liners` crashing on annotated parameters ([ref])
- Fix new lines being added after imports with `# fmt: skip` on them ([ref])

### Packaging

- Releases now include arm64 Windows binaries and wheels ([ref])

### Integrations

- Add `output-file` input to GitHub Action `psf/black` to write formatter output to a
  file for artifact capture and log cleanliness ([ref])

## Version 25.11.0

### Highlights

- Enable base 3.14 support ([ref])
- Add support for the new Python 3.14 t-string syntax introduced by PEP 750 ([ref])

### Stable style

- Fix bug where comments between `# fmt: off` and `# fmt: on` were reformatted ([ref])
- Comments containing fmt directives now preserve their exact formatting instead of
  being normalized ([ref])

### Preview style

- Move `multiline_string_handling` from `--unstable` to `--preview` ([ref])
- Fix bug where module docstrings would be treated as normal strings if preceded by
  comments ([ref])
- Fix bug where python 3.12 generics syntax split line happens weirdly ([ref])
- Standardize type comments to form `# type: <value>` ([ref])
- Fix `fix_fmt_skip_in_one_liners` preview feature to respect `# fmt: skip` for compound
  statements with semicolon-separated bodies ([ref])

### Configuration

- Add `no_cache` option to control caching behavior. ([ref])

### Packaging

- Releases now include arm64 Linux binaries ([ref])

### Output

- Write unchanged content to stdout when excluding formatting from stdin using pipes
  ([ref])

### _Blackd_

- Implemented BlackDClient. This simple python client allows to easily send formatting
  requests to blackd ([ref])

### Integrations

- Enable 3.14 base CI ([ref])
- Enhance GitHub Action `psf/black` to support the `required-version` major-version-only
  "stability" format when using pyproject.toml ([ref])
- Improve error message for vim plugin users. It now handles independently vim version
- Vim: Warn on unsupported Vim and Python versions independently ([ref])
- Vim: Print the import paths when importing black fails ([ref])
- Vim: Fix handling of virtualenvs that have a different Python version ([ref])

## Version 25.9.0

### Highlights

- Remove support for pre-python 3.7 `await/async` as soft keywords/variable names
  ([ref])

### Stable style

- Fix crash while formatting a long `del` statement containing tuples ([ref])
- Fix crash while formatting expressions using the walrus operator in complex `with`
  statements ([ref])
- Handle `# fmt: skip` followed by a comment at the end of file ([ref])
- Fix crash when a tuple appears in the `as` clause of a `with` statement ([ref])
- Fix crash when tuple is used as a context manager inside a `with` statement ([ref])
- Fix crash when formatting a `\` followed by a `\r` followed by a comment ([ref])
- Fix crash on a `\\r\n` ([ref])
- Fix crash on `await ...` (where `...` is a literal `Ellipsis`) ([ref])
- Fix crash on parenthesized expression inside a type parameter bound ([ref])
- Fix crash when using line ranges excluding indented single line decorated items
  ([ref])

### Preview style

- Fix a bug where one-liner functions/conditionals marked with `# fmt: skip` would still
  be formatted ([ref])
- Improve `multiline_string_handling` with ternaries and dictionaries ([ref])
- Fix a bug where `string_processing` would not split f-strings directly after
  expressions ([ref])
- Wrap the `in` clause of comprehensions across lines if necessary ([ref])
- Remove parentheses around multiple exception types in `except` and `except*` without
  `as`. ([ref])
- Add `\r` style newlines to the potential newlines to normalize file newlines both from
  and to ([ref])

### Parser

- Rewrite tokenizer to improve performance and compliance ([ref])
- Fix bug where certain unusual expressions (e.g., lambdas) were not accepted in type
  parameter bounds and defaults. ([ref])

### Performance

- Avoid using an extra process when running with only one worker ([ref])

### Integrations

- Fix the version check in the vim file to reject Python 3.8 ([ref])
- Enhance GitHub Action `psf/black` to read Black version from an additional section in
  pyproject.toml: `[project.dependency-groups]` ([ref])
- Build gallery docker image with python3-slim and reduce image size ([ref])

### Documentation

- Add FAQ entry for windows emoji not displaying ([ref])

## Version 25.1.0

### Highlights

This release introduces the new 2025 stable style ([ref]), stabilizing the following
changes:

- Normalize casing of Unicode escape characters in strings to lowercase ([ref])
- Fix inconsistencies in whether certain strings are detected as docstrings ([ref])
- Consistently add trailing commas to typed function parameters ([ref])
- Remove redundant parentheses in if guards for case blocks ([ref])
- Add parentheses to if clauses in case blocks when the line is too long ([ref])
- Whitespace before `# fmt: skip` comments is no longer normalized ([ref])
- Fix line length computation for certain expressions that involve the power operator
  ([ref])
- Check if there is a newline before the terminating quotes of a docstring ([ref])
- Fix type annotation spacing between `*` and more complex type variable tuple ([ref])

The following changes were not in any previous release:

- Remove parentheses around sole list items ([ref])
- Generic function definitions are now formatted more elegantly: parameters are split
  over multiple lines first instead of type parameter definitions ([ref])

### Stable style

- Fix formatting cells in IPython notebooks with magic methods and starting or trailing
  empty lines ([ref])
- Fix crash when formatting `with` statements containing tuple generators/unpacking
  ([ref])

### Preview style

- Fix/remove string merging changing f-string quotes on f-strings with internal quotes
  ([ref])
- Collapse multiple empty lines after an import into one ([ref])
- Prevent `string_processing` and `wrap_long_dict_values_in_parens` from removing
  parentheses around long dictionary values ([ref])
- Move `wrap_long_dict_values_in_parens` from the unstable to preview style ([ref])

### Packaging

- Store license identifier inside the `License-Expression` metadata field, see
  [PEP 639](https://peps.python.org/pep-0639/). ([ref])

### Performance

- Speed up the `is_fstring_start` function in Black's tokenizer ([ref])

### Integrations

- If using stdin with `--stdin-filename` set to a force excluded path, stdin won't be
  formatted. ([ref])

## Version 24.10.0

### Highlights

- Black is now officially tested with Python 3.13 and provides Python 3.13
  mypyc-compiled wheels. ([ref]) ([ref])
- Black will issue an error when used with Python 3.12.5, due to an upstream memory
  safety issue in Python 3.12.5 that can cause Black's AST safety checks to fail. Please
  use Python 3.12.6 or Python 3.12.4 instead. ([ref])
- Black no longer supports running with Python 3.8 ([ref])

### Stable style

- Fix crashes involving comments in parenthesised return types or `X | Y` style unions.
  ([ref])
- Fix skipping Jupyter cells with unknown `%%` magic ([ref])

### Preview style

- Fix type annotation spacing between * and more complex type variable tuple (i.e.
  `def fn(*args: *tuple[*Ts, T]) -> None: pass`) ([ref])

### Caching

- Fix bug where the cache was shared between runs with and without `--unstable` ([ref])

### Packaging

- Upgrade version of mypyc used to 1.12 beta ([ref]) ([ref])
- `blackd` now requires a newer version of aiohttp. ([ref])

### Output

- Added Python target version information on parse error ([ref])
- Add information about Black version to internal error messages ([ref])

## Version 24.8.0

### Stable style

- Fix crash when `# fmt: off` is used before a closing parenthesis or bracket. ([ref])

### Packaging

- Packaging metadata updated: docs are explicitly linked, the issue tracker is now also
  linked. This improves the PyPI listing for Black. ([ref])

### Parser

- Fix regression where Black failed to parse a multiline f-string containing another
  multiline string ([ref])
- Fix regression where Black failed to parse an escaped single quote inside an f-string
  ([ref])
- Fix bug with Black incorrectly parsing empty lines with a backslash ([ref])
- Fix bugs with Black's tokenizer not handling `\{` inside f-strings very well ([ref])
- Fix incorrect line numbers in the tokenizer for certain tokens within f-strings
  ([ref])

### Performance

- Improve performance when a large directory is listed in `.gitignore` ([ref])

### _Blackd_

- Fix blackd (and all extras installs) for docker container ([ref])

## Version 24.4.2

This is a bugfix release to fix two regressions in the new f-string parser introduced in
24.4.1.

### Parser

- Fix regression where certain complex f-strings failed to parse ([ref])

### Performance

- Fix bad performance on certain complex string literals ([ref])

## Version 24.4.1

### Highlights

- Add support for the new Python 3.12 f-string syntax introduced by PEP 701 ([ref])

### Stable style

- Fix crash involving indented dummy functions containing newlines ([ref])

### Parser

- Add support for type parameter defaults, a new syntactic feature added to Python 3.13
  by PEP 696 ([ref])

### Integrations

- Github Action now works even when `git archive` is skipped ([ref])

## Version 24.4.0

### Stable style

- Fix unwanted crashes caused by AST equivalency check ([ref])

### Preview style

- `if` guards in `case` blocks are now wrapped in parentheses when the line is too long.
  ([ref])
- Stop moving multiline strings to a new line unless inside brackets ([ref])

### Integrations

- Add a new option `use_pyproject` to the GitHub Action `psf/black`. This will read the
  Black version from `pyproject.toml`. ([ref])

## Version 24.3.0

### Highlights

This release is a milestone: it fixes Black's first CVE security vulnerability. If you
run Black on untrusted input, or if you habitually put thousands of leading tab
characters in your docstrings, you are strongly encouraged to upgrade immediately to fix
[CVE-2024-21503](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2024-21503).

This release also fixes a bug in Black's AST safety check that allowed Black to make
incorrect changes to certain f-strings that are valid in Python 3.12 and higher.

### Stable style

- Don't move comments along with delimiters, which could cause crashes ([ref])
- Strengthen AST safety check to catch more unsafe changes to strings. Previous versions
  of Black would incorrectly format the contents of certain unusual f-strings containing
  nested strings with the same quote type. Now, Black will crash on such strings until
  support for the new f-string syntax is implemented. ([ref])
- Fix a bug where line-ranges exceeding the last code line would not work as expected
  ([ref])

### Performance

- Fix catastrophic performance on docstrings that contain large numbers of leading tab
  characters. This fixes
  [CVE-2024-21503](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2024-21503).
  ([ref])

### Documentation

- Note what happens when `--check` is used with `--quiet` ([ref])

## Version 24.2.0

### Stable style

- Fixed a bug where comments where mistakenly removed along with redundant parentheses
  ([ref])

### Preview style

- Move the `hug_parens_with_braces_and_square_brackets` feature to the unstable style
  due to an outstanding crash and proposed formatting tweaks ([ref])
- Fixed a bug where base expressions caused inconsistent formatting of \*\* in ternary
  expression ([ref])
- Checking for newline before adding one on docstring that is almost at the line limit
  ([ref])
- Remove redundant parentheses in `case` statement `if` guards ([ref]).

### Configuration

- Fix issue where _Black_ would ignore input files in the presence of symlinks ([ref])
- _Black_ now ignores `pyproject.toml` that is missing a `tool.black` section when
  discovering project root and configuration. Since _Black_ continues to use version
  control as an indicator of project root, this is expected to primarily change behavior
  for users in a monorepo setup (desirably). If you wish to preserve previous behavior,
  simply add an empty `[tool.black]` to the previously discovered `pyproject.toml`
  ([ref])

### Output

- Black will swallow any `SyntaxWarning`s or `DeprecationWarning`s produced by the `ast`
  module when performing equivalence checks ([ref])

### Integrations

- Add a JSONSchema and provide a validate-pyproject entry-point ([ref])

## Version 24.1.1

Bugfix release to fix a bug that made Black unusable on certain file systems with strict
limits on path length.

### Preview style

- Consistently add trailing comma on typed parameters ([ref])

### Configuration

- Shorten the length of the name of the cache file to fix crashes on file systems that
  do not support long paths ([ref])

## Version 24.1.0

### Highlights

This release introduces the new 2024 stable style ([ref]), stabilizing the following
changes:

- Add parentheses around `if`-`else` expressions ([ref])
- Dummy class and function implementations consisting only of `...` are formatted more
  compactly ([ref])
- If an assignment statement is too long, we now prefer splitting on the right-hand side
  ([ref])
- Hex codes in Unicode escape sequences are now standardized to lowercase ([ref])
- Allow empty first lines at the beginning of most blocks ([ref], [ref])
- Add parentheses around long type annotations ([ref])
- Enforce newline after module docstrings ([ref], [ref])
- Fix incorrect magic trailing comma handling in return types ([ref])
- Remove blank lines before class docstrings ([ref])
- Wrap multiple context managers in parentheses if combined in a single `with` statement
  ([ref])
- Fix bug in line length calculations for power operations ([ref])
- Add trailing commas to collection literals even if there's a comment after the last
  entry ([ref])
- When using `--skip-magic-trailing-comma` or `-C`, trailing commas are stripped from
  subscript expressions with more than 1 element ([ref])
- Add extra blank lines in stubs in a few cases ([ref], [ref])
- Accept raw strings as docstrings ([ref])
- Split long lines in case blocks ([ref])
- Stop removing spaces from walrus operators within subscripts ([ref])
- Fix incorrect formatting of certain async statements ([ref])
- Allow combining `# fmt: skip` with other comments ([ref])

There are already a few improvements in the `--preview` style, which are slated for the
2025 stable style. Try them out and
[share your feedback]([ref]). In the past, the preview
style has included some features that we were not able to stabilize. This year, we're
adding a separate `--unstable` style for features with known problems. Now, the
`--preview` style only includes features that we actually expect to make it into next
year's stable style.

### Stable style

Several bug fixes were made in features that are moved to the stable style in this
release:

- Fix comment handling when parenthesising conditional expressions ([ref])
- Fix bug where spaces were not added around parenthesized walruses in subscripts,
  unlike other binary operators ([ref])
- Remove empty lines before docstrings in async functions ([ref])
- Address a missing case in the change to allow empty lines at the beginning of all
  blocks, except immediately before a docstring ([ref])
- For stubs, fix logic to enforce empty line after nested classes with bodies ([ref])

### Preview style

- Add `--unstable` style, covering preview features that have known problems that would
  block them from going into the stable style. Also add the `--enable-unstable-feature`
  flag; for example, use
  `--enable-unstable-feature hug_parens_with_braces_and_square_brackets` to apply this
  preview feature throughout 2024, even if a later Black release downgrades the feature
  to unstable ([ref])
- Format module docstrings the same as class and function docstrings ([ref])
- Fix crash when using a walrus in a dictionary ([ref])
- Fix unnecessary parentheses when wrapping long dicts ([ref])
- Stop normalizing spaces before `# fmt: skip` comments ([ref])

### Configuration

- Print warning when configuration in `pyproject.toml` contains an invalid key ([ref])
- Fix symlink handling, properly ignoring symlinks that point outside of root ([ref])
- Fix cache mtime logic that resulted in false positive cache hits ([ref])
- Remove the long-deprecated `--experimental-string-processing` flag. This feature can
  currently be enabled with `--preview --enable-unstable-feature string_processing`.
  ([ref])

### Integrations

- Revert the change to run Black's pre-commit integration only on specific git hooks
  ([ref]) for better compatibility with older versions of pre-commit ([ref])

## Version 23.12.1

### Packaging

- Fixed a bug that included dependencies from the `d` extra by default ([ref])

## Version 23.12.0

### Highlights

It's almost 2024, which means it's time for a new edition of _Black_'s stable style!
Together with this release, we'll put out an alpha release 24.1a1 showcasing the draft
2024 stable style, which we'll finalize in the January release. Please try it out and
[share your feedback]([ref]).

This release (23.12.0) will still produce the 2023 style. Most but not all of the
changes in `--preview` mode will be in the 2024 stable style.

### Stable style

- Fix bug where `# fmt: off` automatically dedents when used with the `--line-ranges`
  option, even when it is not within the specified line range. ([ref])
- Fix feature detection for parenthesized context managers ([ref])

### Preview style

- Prefer more equal signs before a break when splitting chained assignments ([ref])
- Standalone form feed characters at the module level are no longer removed ([ref])
- Additional cases of immediately nested tuples, lists, and dictionaries are now
  indented less ([ref])
- Allow empty lines at the beginning of all blocks, except immediately before a
  docstring ([ref])
- Fix crash in preview mode when using a short `--line-length` ([ref])
- Keep suites consisting of only an ellipsis on their own lines if they are not
  functions or class definitions ([ref]) ([ref])

### Configuration

- `--line-ranges` now skips _Black_'s internal stability check in `--safe` mode. This
  avoids a crash on rare inputs that have many unformatted same-content lines. ([ref])

### Packaging

- Upgrade to mypy 1.7.1 ([ref]) ([ref])
- Faster compiled wheels are now available for CPython 3.12 ([ref])

### Integrations

- Enable 3.12 CI ([ref])
- Build docker images in parallel ([ref])
- Build docker images with 3.12 ([ref])

## Version 23.11.0

### Highlights

- Support formatting ranges of lines with the new `--line-ranges` command-line option
  ([ref])

### Stable style

- Fix crash on formatting bytes strings that look like docstrings ([ref])
- Fix crash when whitespace followed a backslash before newline in a docstring ([ref])
- Fix standalone comments inside complex blocks crashing Black ([ref])
- Fix crash on formatting code like `await (a ** b)` ([ref])
- No longer treat leading f-strings as docstrings. This matches Python's behaviour and
  fixes a crash ([ref])

### Preview style

- Multiline dicts and lists that are the sole argument to a function are now indented
  less ([ref])
- Multiline unpacked dicts and lists as the sole argument to a function are now also
  indented less ([ref])
- In f-string debug expressions, quote types that are visible in the final string are
  now preserved ([ref])
- Fix a bug where long `case` blocks were not split into multiple lines. Also enable
  general trailing comma rules on `case` blocks ([ref])
- Keep requiring two empty lines between module-level docstring and first function or
  class definition ([ref])
- Add support for single-line format skip with other comments on the same line ([ref])

### Configuration

- Consistently apply force exclusion logic before resolving symlinks ([ref])
- Fix a bug in the matching of absolute path names in `--include` ([ref])

### Performance

- Fix mypyc builds on arm64 on macOS ([ref])

### Integrations

- Black's pre-commit integration will now run only on git hooks appropriate for a code
  formatter ([ref])

## Version 23.10.1

### Highlights

- Maintenance release to get a fix out for GitHub Action edge case ([ref])

### Preview style

- Fix merging implicit multiline strings that have inline comments ([ref])
- Allow empty first line after block open before a comment or compound statement ([ref])

### Packaging

- Change Dockerfile to hatch + compile black ([ref])

### Integrations

- The summary output for GitHub workflows is now suppressible using the `summary`
  parameter. ([ref])
- Fix the action failing when Black check doesn't pass ([ref])

### Documentation

- It is known Windows documentation CI is broken
  [ref]

## Version 23.10.0

### Stable style

- Fix comments getting removed from inside parenthesized strings ([ref])

### Preview style

- Fix long lines with power operators getting split before the line length ([ref])
- Long type hints are now wrapped in parentheses and properly indented when split across
  multiple lines ([ref])
- Magic trailing commas are now respected in return types. ([ref])
- Require one empty line after module-level docstrings. ([ref])
- Treat raw triple-quoted strings as docstrings ([ref])

### Configuration

- Fix cache versioning logic when `BLACK_CACHE_DIR` is set ([ref])

### Parser

- Fix bug where attributes named `type` were not accepted inside `match` statements
  ([ref])
- Add support for PEP 695 type aliases containing lambdas and other unusual expressions
  ([ref])

### Output

- Black no longer attempts to provide special errors for attempting to format Python 2
  code ([ref])
- Black will more consistently print stacktraces on internal errors in verbose mode
  ([ref])

### Integrations

- The action output displayed in the job summary is now wrapped in Markdown ([ref])

## Version 23.9.1

Due to various issues, the previous release (23.9.0) did not include compiled mypyc
wheels, which make Black significantly faster. These issues have now been fixed, and
this release should come with compiled wheels once again.

There will be no wheels for Python 3.12 due to a bug in mypyc. We will provide 3.12
wheels in a future release as soon as the mypyc bug is fixed.

### Packaging

- Upgrade to mypy 1.5.1 ([ref])

### Performance

- Store raw tuples instead of NamedTuples in Black's cache, improving performance and
  decreasing the size of the cache ([ref])

## Version 23.9.0

### Preview style

- More concise formatting for dummy implementations ([ref])
- In stub files, add a blank line between a statement with a body (e.g an
  `if sys.version_info > (3, x):`) and a function definition on the same level ([ref])
- Fix a bug whereby spaces were removed from walrus operators within subscript([ref])

### Configuration

- Black now applies exclusion and ignore logic before resolving symlinks ([ref])

### Performance

- Avoid importing `IPython` if notebook cells do not contain magics ([ref])
- Improve caching by comparing file hashes as fallback for mtime and size ([ref])

### _Blackd_

- Fix an issue in `blackd` with single character input ([ref])

### Integrations

- Black now has an
  [official pre-commit mirror](https://github.com/psf/black-pre-commit-mirror). Swapping
  `https://code.example.com/psf/black` to `https://github.com/psf/black-pre-commit-mirror` in
  your `.pre-commit-config.yaml` will make Black about 2x faster ([ref])
- The `.black.env` folder specified by `ENV_PATH` will now be removed on the completion
  of the GitHub Action ([ref])

## Version 23.7.0

### Highlights

- Runtime support for Python 3.7 has been removed. Formatting 3.7 code will still be
  supported until further notice ([ref])

### Stable style

- Fix a bug where an illegal trailing comma was added to return type annotations using
  PEP 604 unions ([ref])
- Fix several bugs and crashes where comments in stub files were removed or mishandled
  under some circumstances ([ref])
- Fix a crash with multi-line magic comments like `type: ignore` within parentheses
  ([ref])
- Fix error in AST validation when _Black_ removes trailing whitespace in a type comment
  ([ref])

### Preview style

- Implicitly concatenated strings used as function args are no longer wrapped inside
  parentheses ([ref])
- Remove blank lines between a class definition and its docstring ([ref])

### Configuration

- The `--workers` argument to _Black_ can now be specified via the `BLACK_NUM_WORKERS`
  environment variable ([ref])
- `.pytest_cache`, `.ruff_cache` and `.vscode` are now excluded by default ([ref])
- Fix _Black_ not honouring `pyproject.toml` settings when running `--stdin-filename`
  and the `pyproject.toml` found isn't in the current working directory ([ref])
- _Black_ will now error if `exclude` and `extend-exclude` have invalid data types in
  `pyproject.toml`, instead of silently doing the wrong thing ([ref])

### Packaging

- Upgrade mypyc from 0.991 to 1.3 ([ref])
- Remove patching of Click that mitigated errors on Python 3.6 with `LANG=C` ([ref])

### Parser

- Add support for the new PEP 695 syntax in Python 3.12 ([ref])

### Performance

- Speed up _Black_ significantly when the cache is full ([ref])
- Avoid importing `IPython` in a case where we wouldn't need it ([ref])

### Output

- Use aware UTC datetimes internally, avoids deprecation warning on Python 3.12 ([ref])
- Change verbose logging to exactly mirror _Black_'s logic for source discovery ([ref])

### _Blackd_

- The `blackd` argument parser now shows the default values for options in their help
  text ([ref])

### Integrations

- Black is now tested with
  [`PYTHONWARNDEFAULTENCODING = 1`](https://docs.python.org/3/library/io.html#io-encoding-warning)
  ([ref])
- Update GitHub Action to display black output in the job summary ([ref])

### Documentation

- Add a CITATION.cff file to the root of the repository, containing metadata on how to
  cite this software ([ref])
- Update the _classes_ and _exceptions_ documentation in Developer reference to match
  the latest code base ([ref])

## Version 23.3.0

### Highlights

This release fixes a longstanding confusing behavior in Black's GitHub action, where the
version of the action did not determine the version of Black being run (issue [ref]). In
addition, there is a small bug fix around imports and a number of improvements to the
preview style.

Please try out the
[preview style](https://black.readthedocs.io/en/stable/the_black_code_style/future_style.html#preview-style)
with `black --preview` and tell us your feedback. All changes in the preview style are
expected to become part of Black's stable style in January 2024.

### Stable style

- Import lines with `# fmt: skip` and `# fmt: off` no longer have an extra blank line
  added when they are right after another import line ([ref])

### Preview style

- Add trailing commas to collection literals even if there's a comment after the last
  entry ([ref])
- `async def`, `async for`, and `async with` statements are now formatted consistently
  compared to their non-async version. ([ref])
- `with` statements that contain two context managers will be consistently wrapped in
  parentheses ([ref])
- Let string splitters respect [East Asian Width](https://www.unicode.org/reports/tr11/)
  ([ref])
- Now long string literals can be split after East Asian commas and periods (`、` U+3001
  IDEOGRAPHIC COMMA, `。` U+3002 IDEOGRAPHIC FULL STOP, & `，` U+FF0C FULLWIDTH COMMA)
  besides before spaces ([ref])
- For stubs, enforce one blank line after a nested class with a body other than just
  `...` ([ref])
- Improve handling of multiline strings by changing line split behavior ([ref])

### Parser

- Added support for formatting files with invalid type comments ([ref])

### Integrations

- Update GitHub Action to use the version of Black equivalent to action's version if
  version input is not specified ([ref])
- Fix missing Python binary path in autoload script for vim ([ref])

### Documentation

- Document that only the most recent release is supported for security issues;
  vulnerabilities should be reported through Tidelift ([ref])

## Version 23.1.0

### Highlights

This is the first release of 2023, and following our
[stability policy](https://black.readthedocs.io/en/stable/the_black_code_style/index.html#stability-policy),
it comes with a number of improvements to our stable style, including improvements to
empty line handling, removal of redundant parentheses in several contexts, and output
that highlights implicitly concatenated strings better.

There are also many changes to the preview style; try out `black --preview` and give us
feedback to help us set the stable style for next year.

In addition to style changes, Black now automatically infers the supported Python
versions from your `pyproject.toml` file, removing the need to set Black's target
versions separately.

### Stable style

- Introduce the 2023 stable style, which incorporates most aspects of last year's
  preview style ([ref]). Specific changes:
  - Enforce empty lines before classes and functions with sticky leading comments
    ([ref]) (22.12.0)
  - Reformat empty and whitespace-only files as either an empty file (if no newline is
    present) or as a single newline character (if a newline is present) ([ref])
    (22.12.0)
  - Implicitly concatenated strings used as function args are now wrapped inside
    parentheses ([ref]) (22.12.0)
  - Correctly handle trailing commas that are inside a line's leading non-nested parens
    ([ref]) (22.12.0)
  - `--skip-string-normalization` / `-S` now prevents docstring prefixes from being
    normalized as expected ([ref]) (since 22.8.0)
  - When using `--skip-magic-trailing-comma` or `-C`, trailing commas are stripped from
    subscript expressions with more than 1 element ([ref]) (22.8.0)
  - Implicitly concatenated strings inside a list, set, or tuple are now wrapped inside
    parentheses ([ref]) (22.8.0)
  - Fix a string merging/split issue when a comment is present in the middle of
    implicitly concatenated strings on its own line ([ref]) (22.8.0)
  - Docstring quotes are no longer moved if it would violate the line length limit
    ([ref], [ref]) (22.6.0)
  - Parentheses around return annotations are now managed ([ref]) (22.6.0)
  - Remove unnecessary parentheses around awaited objects ([ref]) (22.6.0)
  - Remove unnecessary parentheses in `with` statements ([ref]) (22.6.0)
  - Remove trailing newlines after code block open ([ref]) (22.6.0)
  - Code cell separators `#%%` are now standardised to `# %%` ([ref]) (22.3.0)
  - Remove unnecessary parentheses from `except` statements ([ref]) (22.3.0)
  - Remove unnecessary parentheses from tuple unpacking in `for` loops ([ref]) (22.3.0)
  - Avoid magic-trailing-comma in single-element subscripts ([ref]) (22.3.0)
- Fix a crash when a colon line is marked between `# fmt: off` and `# fmt: on` ([ref])

### Preview style

- Format hex codes in unicode escape sequences in string literals ([ref])
- Add parentheses around `if`-`else` expressions ([ref])
- Improve performance on large expressions that contain many strings ([ref])
- Fix a crash in preview style with assert + parenthesized string ([ref])
- Fix crashes in preview style with walrus operators used in function return annotations
  and except clauses ([ref])
- Fix a crash in preview advanced string processing where mixed implicitly concatenated
  regular and f-strings start with an empty span ([ref])
- Fix a crash in preview advanced string processing where a standalone comment is placed
  before a dict's value ([ref])
- Fix an issue where extra empty lines are added when a decorator has `# fmt: skip`
  applied or there is a standalone comment between decorators ([ref])
- Do not put the closing quotes in a docstring on a separate line, even if the line is
  too long ([ref])
- Long values in dict literals are now wrapped in parentheses; correspondingly
  unnecessary parentheses around short values in dict literals are now removed; long
  string lambda values are now wrapped in parentheses ([ref])
- Fix two crashes in preview style involving edge cases with docstrings ([ref])
- Exclude string type annotations from improved string processing; fix crash when the
  return type annotation is stringified and spans across multiple lines ([ref])
- Wrap multiple context managers in parentheses when targeting Python 3.9+ ([ref])
- Fix several crashes in preview style with walrus operators used in `with` statements
  or tuples ([ref])
- Fix an invalid quote escaping bug in f-string expressions where it produced invalid
  code. Implicitly concatenated f-strings with different quotes can now be merged or
  quote-normalized by changing the quotes used in expressions. ([ref])
- Fix crash on `await (yield)` when Black is compiled with mypyc ([ref])

### Configuration

- Black now tries to infer its `--target-version` from the project metadata specified in
  `pyproject.toml` ([ref])

### Packaging

- Upgrade mypyc from `0.971` to `0.991` so mypycified _Black_ can be built on armv7
  ([ref])
  - This also fixes some crashes while using compiled Black with a debug build of
    CPython
- Drop specific support for the `tomli` requirement on 3.11 alpha releases, working
  around a bug that would cause the requirement not to be installed on any non-final
  Python releases ([ref])
- Black now depends on `packaging` version `22.0` or later. This is required for new
  functionality that needs to parse part of the project metadata ([ref])

### Output

- Calling `black --help` multiple times will return the same help contents each time
  ([ref])
- Verbose logging now shows the values of `pyproject.toml` configuration variables
  ([ref])
- Fix false symlink detection messages in verbose output due to using an incorrect
  relative path to the project root ([ref])

### Integrations

- Move 3.11 CI to normal flow now that all dependencies support 3.11 ([ref])
- Docker: Add new `latest_prerelease` tag automation to follow latest black alpha
  release on docker images ([ref])

### Documentation

- Expand `vim-plug` installation instructions to offer more explicit options ([ref])

## Version 22.12.0

### Preview style

- Enforce empty lines before classes and functions with sticky leading comments ([ref])
- Reformat empty and whitespace-only files as either an empty file (if no newline is
  present) or as a single newline character (if a newline is present) ([ref])
- Implicitly concatenated strings used as function args are now wrapped inside
  parentheses ([ref])
- For assignment statements, prefer splitting the right hand side if the left hand side
  fits on a single line ([ref])
- Correctly handle trailing commas that are inside a line's leading non-nested parens
  ([ref])

### Configuration

- Fix incorrectly applied `.gitignore` rules by considering the `.gitignore` location
  and the relative path to the target file ([ref])
- Fix incorrectly ignoring `.gitignore` presence when more than one source directory is
  specified ([ref])

### Parser

- Parsing support has been added for walruses inside generator expression that are
  passed as function args (for example,
  `any(match := my_re.match(text) for text in texts)`) ([ref]).

### Integrations

- Vim plugin: Optionally allow using the system installation of Black via
  `let g:black_use_virtualenv = 0`([ref])

## Version 22.10.0

### Highlights

- Runtime support for Python 3.6 has been removed. Formatting 3.6 code will still be
  supported until further notice.

### Stable style

- Fix a crash when `# fmt: on` is used on a different block level than `# fmt: off`
  ([ref])

### Preview style

- Fix a crash when formatting some dicts with parenthesis-wrapped long string keys
  ([ref])

### Configuration

- `.ipynb_checkpoints` directories are now excluded by default ([ref])
- Add `--skip-source-first-line` / `-x` option to ignore the first line of source code
  while formatting ([ref])

### Packaging

- Executables made with PyInstaller will no longer crash when formatting several files
  at once on macOS. Native x86-64 executables for macOS are available once again.
  ([ref])
- Hatchling is now used as the build backend. This will not have any effect for users
  who install Black with its wheels from PyPI. ([ref])
- Faster compiled wheels are now available for CPython 3.11 ([ref])

### _Blackd_

- Windows style (CRLF) newlines will be preserved ([ref]).

### Integrations

- Vim plugin: add flag (`g:black_preview`) to enable/disable the preview style ([ref])
- Update GitHub Action to support formatting of Jupyter Notebook files via a `jupyter`
  option ([ref])
- Update GitHub Action to support use of version specifiers (e.g. `<23`) for Black
  version ([ref])

## Version 22.8.0

### Highlights

- Python 3.11 is now supported, except for _blackd_ as aiohttp does not support 3.11 as
  of publishing ([ref])
- This is the last release that supports running _Black_ on Python 3.6 (formatting 3.6
  code will continue to be supported until further notice)
- Reword the stability policy to say that we may, in rare cases, make changes that
  affect code that was not previously formatted by _Black_ ([ref])

### Stable style

- Fix an infinite loop when using `# fmt: on/off` in the middle of an expression or code
  block ([ref])
- Fix incorrect handling of `# fmt: skip` on colon (`:`) lines ([ref])
- Comments are no longer deleted when a line had spaces removed around power operators
  ([ref])

### Preview style

- Single-character closing docstring quotes are no longer moved to their own line as
  this is invalid. This was a bug introduced in version 22.6.0. ([ref])
- `--skip-string-normalization` / `-S` now prevents docstring prefixes from being
  normalized as expected ([ref])
- When using `--skip-magic-trailing-comma` or `-C`, trailing commas are stripped from
  subscript expressions with more than 1 element ([ref])
- Implicitly concatenated strings inside a list, set, or tuple are now wrapped inside
  parentheses ([ref])
- Fix a string merging/split issue when a comment is present in the middle of implicitly
  concatenated strings on its own line ([ref])

### _Blackd_

- `blackd` now supports enabling the preview style via the `X-Preview` header ([ref])

### Configuration

- Black now uses the presence of debug f-strings to detect target version ([ref])
- Fix misdetection of project root and verbose logging of sources in cases involving
  `--stdin-filename` ([ref])
- Immediate `.gitignore` files in source directories given on the command line are now
  also respected, previously only `.gitignore` files in the project root and
  automatically discovered directories were respected ([ref])

### Documentation

- Recommend using BlackConnect in IntelliJ IDEs ([ref])

### Integrations

- Vim plugin: prefix messages with `Black: ` so it's clear they come from Black ([ref])
- Docker: changed to a /opt/venv installation + added to PATH to be available to
  non-root users ([ref])

### Output

- Change from deprecated `asyncio.get_event_loop()` to create our event loop which
  removes DeprecationWarning ([ref])
- Remove logging from internal `blib2to3` library since it regularly emits error logs
  about failed caching that can and should be ignored ([ref])

### Parser

- Type comments are now included in the AST equivalence check consistently so accidental
  deletion raises an error. Though type comments can't be tracked when running on PyPy
  3.7 due to standard library limitations. ([ref])

### Performance

- Reduce Black's startup time when formatting a single file by 15-30% ([ref])

## Version 22.6.0

### Style

- Fix unstable formatting involving `#fmt: skip` and `# fmt:skip` comments (notice the
  lack of spaces) ([ref])

### Preview style

- Docstring quotes are no longer moved if it would violate the line length limit ([ref])
- Parentheses around return annotations are now managed ([ref])
- Remove unnecessary parentheses around awaited objects ([ref])
- Remove unnecessary parentheses in `with` statements ([ref])
- Remove trailing newlines after code block open ([ref])

### Integrations

- Add `scripts/migrate-black.py` script to ease introduction of Black to a Git project
  ([ref])

### Output

- Output Python version and implementation as part of `--version` flag ([ref])

### Packaging

- Use `tomli` instead of `tomllib` on Python 3.11 builds where `tomllib` is not
  available ([ref])

### Parser

- [PEP 654](https://peps.python.org/pep-0654/#except) syntax (for example,
  `except *ExceptionGroup:`) is now supported ([ref])
- [PEP 646](https://peps.python.org/pep-0646) syntax (for example,
  `Array[Batch, *Shape]` or `def fn(*args: *T) -> None`) is now supported ([ref])

### Vim Plugin

- Fix `strtobool` function. It didn't parse true/on/false/off. ([ref])

## Version 22.3.0

### Preview style

- Code cell separators `#%%` are now standardised to `# %%` ([ref])
- Remove unnecessary parentheses from `except` statements ([ref])
- Remove unnecessary parentheses from tuple unpacking in `for` loops ([ref])
- Avoid magic-trailing-comma in single-element subscripts ([ref])

### Configuration

- Do not format `__pypackages__` directories by default ([ref])
- Add support for specifying stable version with `--required-version` ([ref]).
- Avoid crashing when the user has no homedir ([ref])
- Avoid crashing when md5 is not available ([ref])
- Fix handling of directory junctions on Windows ([ref])

### Documentation

- Update pylint config documentation ([ref])

### Integrations

- Move test to disable plugin in Vim/Neovim, which speeds up loading ([ref])

### Output

- In verbose mode, log when _Black_ is using user-level config ([ref])

### Packaging

- Fix Black to work with Click 8.1.0 ([ref])
- On Python 3.11 and newer, use the standard library's `tomllib` instead of `tomli`
  ([ref])
- `black-primer`, the deprecated internal devtool, has been removed and copied to a
  [separate repository](https://github.com/cooperlees/black-primer) ([ref])

### Parser

- Black can now parse starred expressions in the target of `for` and `async for`
  statements, e.g `for item in *items_1, *items_2: pass` ([ref]).

## Version 22.1.0

At long last, _Black_ is no longer a beta product! This is the first non-beta release
and the first release covered by our new
[stability policy](https://black.readthedocs.io/en/stable/the_black_code_style/index.html#stability-policy).

### Highlights

- **Remove Python 2 support** ([ref])
- Introduce the `--preview` flag ([ref])

### Style

- Deprecate `--experimental-string-processing` and move the functionality under
  `--preview` ([ref])
- For stubs, one blank line between class attributes and methods is now kept if there's
  at least one pre-existing blank line ([ref])
- Black now normalizes string prefix order ([ref])
- Remove spaces around power operators if both operands are simple ([ref])
- Work around bug that causes unstable formatting in some cases in the presence of the
  magic trailing comma ([ref])
- Use parentheses for attribute access on decimal float and int literals ([ref])
- Don't add whitespace for attribute access on hexadecimal, binary, octal, and complex
  literals ([ref])
- Treat blank lines in stubs the same inside top-level `if` statements ([ref])
- Fix unstable formatting with semicolons and arithmetic expressions ([ref])
- Fix unstable formatting around magic trailing comma ([ref])

### Parser

- Fix mapping cases that contain as-expressions, like `case {"key": 1 | 2 as password}`
  ([ref])
- Fix cases that contain multiple top-level as-expressions, like `case 1 as a, 2 as b`
  ([ref])
- Fix call patterns that contain as-expressions with keyword arguments, like
  `case Foo(bar=baz as quux)` ([ref])
- Tuple unpacking on `return` and `yield` constructs now implies 3.8+ ([ref])
- Unparenthesized tuples on annotated assignments (e.g
  `values: Tuple[int, ...] = 1, 2, 3`) now implies 3.8+ ([ref])
- Fix handling of standalone `match()` or `case()` when there is a trailing newline or a
  comment inside of the parentheses. ([ref])
- `from __future__ import annotations` statement now implies Python 3.7+ ([ref])

### Performance

- Speed-up the new backtracking parser about 4X in general (enabled when
  `--target-version` is set to 3.10 and higher). ([ref])
- _Black_ is now compiled with [mypyc](https://github.com/mypyc/mypyc) for an overall 2x
  speed-up. 64-bit Windows, MacOS, and Linux (not including musl) are supported. ([ref],
  [ref])

### Configuration

- Do not accept bare carriage return line endings in pyproject.toml ([ref])
- Add configuration option (`python-cell-magics`) to format cells with custom magics in
  Jupyter Notebooks ([ref])
- Allow setting custom cache directory on all platforms with environment variable
  `BLACK_CACHE_DIR` ([ref]).
- Enable Python 3.10+ by default, without any extra need to specify
  `--target-version=py310`. ([ref])
- Make passing `SRC` or `--code` mandatory and mutually exclusive ([ref])

### Output

- Improve error message for invalid regular expression ([ref])
- Improve error message when parsing fails during AST safety check by embedding the
  underlying SyntaxError ([ref])
- No longer color diff headers white as it's unreadable in light themed terminals
  ([ref])
- Text coloring added in the final statistics ([ref])
- Verbose mode also now describes how a project root was discovered and which paths will
  be formatted. ([ref])

### Packaging

- All upper version bounds on dependencies have been removed ([ref])
- `typing-extensions` is no longer a required dependency in Python 3.10+ ([ref])
- Set `click` lower bound to `8.0.0` ([ref])

### Integrations

- Update GitHub action to support containerized runs ([ref])

### Documentation

- Change protocol in pip installation instructions to `https://` ([ref])
- Change HTML theme to Furo primarily for its responsive design and mobile support
  ([ref])
- Deprecate the `black-primer` tool ([ref])
- Document Python support policy ([ref])

## Version 21.12b0

### _Black_

- Fix determination of f-string expression spans ([ref])
- Fix bad formatting of error messages about EOF in multi-line statements ([ref])
- Functions and classes in blocks now have more consistent surrounding spacing ([ref])

#### Jupyter Notebook support

- Cell magics are now only processed if they are known Python cell magics. Earlier, all
  cell magics were tokenized, leading to possible indentation errors e.g. with
  `%%writefile`. ([ref])
- Fix assignment to environment variables in Jupyter Notebooks ([ref])

#### Python 3.10 support

- Point users to using `--target-version py310` if we detect 3.10-only syntax ([ref])
- Fix `match` statements with open sequence subjects, like `match a, b:` or
  `match a, *b:` ([ref]) ([ref])
- Fix `match`/`case` statements that contain `match`/`case` soft keywords multiple
  times, like `match re.match()` ([ref])
- Fix `case` statements with an inline body ([ref])
- Fix styling of starred expressions inside `match` subject ([ref])
- Fix parser error location on invalid syntax in a `match` statement ([ref])
- Fix Python 3.10 support on platforms without ProcessPoolExecutor ([ref])
- Improve parsing performance on code that uses `match` under `--target-version py310`
  up to ~50% ([ref])

### Packaging

- Remove dependency on `regex` ([ref]) ([ref])

## Version 21.11b1

### _Black_

- Bumped regex version minimum to 2021.4.4 to fix Pattern class usage ([ref])

## Version 21.11b0

### _Black_

- Warn about Python 2 deprecation in more cases by improving Python 2 only syntax
  detection ([ref])
- Add experimental PyPy support ([ref])
- Add partial support for the match statement. As it's experimental, it's only enabled
  when `--target-version py310` is explicitly specified ([ref])
- Add support for parenthesized with ([ref])
- Declare support for Python 3.10 for running Black ([ref])

### Integrations

- Fixed vim plugin with Python 3.10 by removing deprecated distutils import ([ref])
- The vim plugin now parses `skip_magic_trailing_comma` from pyproject.toml ([ref])

## Version 21.10b0

### _Black_

- Document stability policy, that will apply for non-beta releases ([ref])
- Add new `--workers` parameter ([ref])
- Fixed feature detection for positional-only arguments in lambdas ([ref])
- Bumped typed-ast version minimum to 1.4.3 for 3.10 compatibility ([ref])
- Fixed a Python 3.10 compatibility issue where the loop argument was still being passed
  even though it has been removed ([ref])
- Deprecate Python 2 formatting support ([ref])

### _Blackd_

- Remove dependency on aiohttp-cors ([ref])
- Bump required aiohttp version to 3.7.4 ([ref])

### _Black-Primer_

- Add primer support for --projects ([ref])
- Print primer summary after individual failures ([ref])

### Integrations

- Allow to pass `target_version` in the vim plugin ([ref])
- Install build tools in docker file and use multi-stage build to keep the image size
  down ([ref])

## Version 21.9b0

### Packaging

- Fix missing modules in self-contained binaries ([ref])
- Fix missing toml extra used during installation ([ref])

## Version 21.8b0

### _Black_

- Add support for formatting Jupyter Notebook files ([ref])
- Move from `appdirs` dependency to `platformdirs` ([ref])
- Present a more user-friendly error if .gitignore is invalid ([ref])
- The failsafe for accidentally added backslashes in f-string expressions has been
  hardened to handle more edge cases during quote normalization ([ref])
- Avoid changing a function return type annotation's type to a tuple by adding a
  trailing comma ([ref])
- Parsing support has been added for unparenthesized walruses in set literals, set
  comprehensions, and indices ([ref]).
- Pin `setuptools-scm` build-time dependency version ([ref])
- Exclude typing-extensions version 3.10.0.1 due to it being broken on Python 3.10
  ([ref])

### _Blackd_

- Replace sys.exit(-1) with raise ImportError as it plays more nicely with tools that
  scan installed packages ([ref])

### Integrations

- The provided pre-commit hooks no longer specify `language_version` to avoid overriding
  `default_language_version` ([ref])

## Version 21.7b0

### _Black_

- Configuration files using TOML features higher than spec v0.5.0 are now supported
  ([ref])
- Add primer support and test for code piped into black via STDIN ([ref])
- Fix internal error when `FORCE_OPTIONAL_PARENTHESES` feature is enabled ([ref])
- Accept empty stdin ([ref])
- Provide a more useful error when parsing fails during AST safety checks ([ref])

### Docker

- Add new `latest_release` tag automation to follow latest black release on docker
  images ([ref])

### Integrations

- The vim plugin now searches upwards from the directory containing the current buffer
  instead of the current working directory for pyproject.toml. ([ref])
- The vim plugin now reads the correct string normalization option in pyproject.toml
  ([ref])
- The vim plugin no longer crashes Black when there's boolean values in pyproject.toml
  ([ref])

## Version 21.6b0

### _Black_

- Fix failure caused by `fmt: skip` and indentation ([ref])
- Account for += assignment when deciding whether to split string ([ref])
- Correct max string length calculation when there are string operators ([ref])
- Fixed option usage when using the `--code` flag ([ref])
- Do not call `uvloop.install()` when _Black_ is used as a library ([ref])
- Added `--required-version` option to require a specific version to be running ([ref])
- Fix incorrect custom breakpoint indices when string group contains fake f-strings
  ([ref])
- Fix regression where `R` prefixes would be lowercased for docstrings ([ref])
- Fix handling of named escapes (`\N{...}`) when `--experimental-string-processing` is
  used ([ref])

### Integrations

- The official Black action now supports choosing what version to use, and supports the
  major 3 OSes. ([ref])

## Version 21.5b2

### _Black_

- A space is no longer inserted into empty docstrings ([ref])
- Fix handling of .gitignore files containing non-ASCII characters on Windows ([ref])
- Respect `.gitignore` files in all levels, not only `root/.gitignore` file (apply
  `.gitignore` rules like `git` does) ([ref])
- Restored compatibility with Click 8.0 on Python 3.6 when LANG=C used ([ref])
- Add extra uvloop install + import support if in python env ([ref])
- Fix --experimental-string-processing crash when matching parens are not found ([ref])
- Make sure to split lines that start with a string operator ([ref])
- Fix regular expression that black uses to identify f-expressions ([ref])

### _Blackd_

- Add a lower bound for the `aiohttp-cors` dependency. Only 0.4.0 or higher is
  supported. ([ref])

### Packaging

- Release self-contained x86_64 MacOS binaries as part of the GitHub release pipeline
  ([ref])
- Always build binaries with the latest available Python ([ref])

### Documentation

- Add discussion of magic comments to FAQ page ([ref])
- `--experimental-string-processing` will be enabled by default in the future ([ref])
- Fix typos discovered by codespell ([ref])
- Fix Vim plugin installation instructions. ([ref])
- Add new Frequently Asked Questions page ([ref])
- Fix encoding + symlink issues preventing proper build on Windows ([ref])

## Version 21.5b1

### _Black_

- Refactor `src/black/__init__.py` into many files ([ref])

### Documentation

- Replaced all remaining references to the
  [`master`](https://code.example.com/psf/black/tree/main) branch with the
  [`main`](https://code.example.com/psf/black/tree/main) branch. Some additional changes in
  the source code were also made. ([ref])
- Significantly reorganized the documentation to make much more sense. Check them out by
  heading over to [the stable docs on RTD](https://black.readthedocs.io/en/stable/).
  ([ref])

## Version 21.5b0

### _Black_

- Set `--pyi` mode if `--stdin-filename` ends in `.pyi` ([ref])
- Stop detecting target version as Python 3.9+ with pre-PEP-614 decorators that are
  being called but with no arguments ([ref])

### _Black-Primer_

- Add `--no-diff` to black-primer to suppress formatting changes ([ref])

## Version 21.4b2

### _Black_

- Fix crash if the user configuration directory is inaccessible. ([ref])

- Clarify
  [circumstances](https://code.example.com/psf/black/blob/master/docs/the_black_code_style.md#pragmatism)
  in which _Black_ may change the AST ([ref])

- Allow `.gitignore` rules to be overridden by specifying `exclude` in `pyproject.toml`
  or on the command line. ([ref])

### _Packaging_

- Install `primer.json` (used by `black-primer` by default) with black. ([ref])

## Version 21.4b1

### _Black_

- Fix crash on docstrings ending with "\\ ". ([ref])

- Fix crash when atypical whitespace is cleaned out of dostrings ([ref])

- Reflect the `--skip-magic-trailing-comma` and `--experimental-string-processing` flags
  in the name of the cache file. Without this fix, changes in these flags would not take
  effect if the cache had already been populated. ([ref])

- Don't remove necessary parentheses from assignment expression containing assert /
  return statements. ([ref])

### _Packaging_

- Bump pathspec to >= 0.8.1 to solve invalid .gitignore exclusion handling

## Version 21.4b0

### _Black_

- Fixed a rare but annoying formatting instability created by the combination of
  optional trailing commas inserted by `Black` and optional parentheses looking at
  pre-existing "magic" trailing commas. This fixes issue [ref] and all of its many many
  duplicates. ([ref])

- `Black` now processes one-line docstrings by stripping leading and trailing spaces,
  and adding a padding space when needed to break up """". ([ref])

- `Black` now cleans up leading non-breaking spaces in comments ([ref])

- `Black` now respects `--skip-string-normalization` when normalizing multiline
  docstring quotes ([ref])

- `Black` no longer removes all empty lines between non-function code and decorators
  when formatting typing stubs. Now `Black` enforces a single empty line. ([ref])

- `Black` no longer adds an incorrect space after a parenthesized assignment expression
  in if/while statements ([ref])

- Added `--skip-magic-trailing-comma` / `-C` to avoid using trailing commas as a reason
  to split lines ([ref])

- fixed a crash when PWD=/ on POSIX ([ref])

- fixed "I/O operation on closed file" when using --diff ([ref])

- Prevent coloured diff output being interleaved with multiple files ([ref])

- Added support for PEP 614 relaxed decorator syntax on python 3.9 ([ref])

- Added parsing support for unparenthesized tuples and yield expressions in annotated
  assignments ([ref])

- added `--extend-exclude` argument (PR [ref])

- speed up caching by avoiding pathlib ([ref])

- `--diff` correctly indicates when a file doesn't end in a newline ([ref])

- Added `--stdin-filename` argument to allow stdin to respect `--force-exclude` rules
  ([ref])

- Lines ending with `fmt: skip` will now be not formatted ([ref])

- PR [ref]: Black no longer relies on typed-ast for Python 3.8 and higher

- PR [ref]: Python 2 support is now optional, install with
  `python3 -m pip install black[python2]` to maintain support.

- Exclude `venv` directory by default ([ref])

- Fixed "Black produced code that is not equivalent to the source" when formatting
  Python 2 docstrings ([ref])

### _Packaging_

- Self-contained native _Black_ binaries are now provided for releases via GitHub
  Releases ([ref])

## Version 20.8b1

### _Packaging_

- explicitly depend on Click 7.1.2 or newer as `Black` no longer works with versions
  older than 7.0

## Version 20.8b0

### _Black_

- re-implemented support for explicit trailing commas: now it works consistently within
  any bracket pair, including nested structures ([ref] and duplicates)

- `Black` now reindents docstrings when reindenting code around it ([ref])

- `Black` now shows colored diffs ([ref])

- `Black` is now packaged using 'py3' tagged wheels ([ref])

- `Black` now supports Python 3.8 code, e.g. star expressions in return statements
  ([ref])

- `Black` no longer normalizes capital R-string prefixes as those have a
  community-accepted meaning ([ref])

- `Black` now uses exit code 2 when specified configuration file doesn't exit ([ref])

- `Black` now works on AWS Lambda ([ref])

- added `--force-exclude` argument ([ref])

- removed deprecated `--py36` option ([ref])

- fixed `--diff` output when EOF is encountered ([ref])

- fixed `# fmt: off` handling around decorators ([ref])

- fixed unstable formatting with some `# type: ignore` comments ([ref])

- fixed invalid removal on organizing brackets followed by indexing ([ref])

- introduced `black-primer`, a CI tool that allows us to run regression tests against
  existing open source users of Black ([ref])

- introduced property-based fuzzing to our test suite based on Hypothesis and
  Hypothersmith ([ref])

- implemented experimental and disabled by default long string rewrapping ([ref]),
  hidden under a `--experimental-string-processing` flag while it's being worked on;
  this is an undocumented and unsupported feature, you lose Internet points for
  depending on it ([ref])

### Vim plugin

- prefer virtualenv packages over global packages ([ref])

## Version 19.10b0

- added support for PEP 572 assignment expressions ([ref])

- added support for PEP 570 positional-only arguments ([ref])

- added support for async generators ([ref])

- added support for pre-splitting collections by putting an explicit trailing comma
  inside ([ref])

- added `black -c` as a way to format code passed from the command line ([ref])

- --safe now works with Python 2 code ([ref])

- fixed grammar selection for Python 2-specific code ([ref])

- fixed feature detection for trailing commas in function definitions and call sites
  ([ref])

- `# fmt: off`/`# fmt: on` comment pairs placed multiple times within the same block of
  code now behave correctly ([ref])

- _Black_ no longer crashes on Windows machines with more than 61 cores ([ref])

- _Black_ no longer crashes on standalone comments prepended with a backslash ([ref])

- _Black_ no longer crashes on `from` ... `import` blocks with comments ([ref])

- _Black_ no longer crashes on Python 3.7 on some platform configurations ([ref])

- _Black_ no longer fails on comments in from-imports ([ref])

- _Black_ no longer fails when the file starts with a backslash ([ref])

- _Black_ no longer merges regular comments with type comments ([ref])

- _Black_ no longer splits long lines that contain type comments ([ref])

- removed unnecessary parentheses around `yield` expressions ([ref])

- added parentheses around long tuples in unpacking assignments ([ref])

- added parentheses around complex powers when they are prefixed by a unary operator
  ([ref])

- fixed bug that led _Black_ format some code with a line length target of 1 ([ref])

- _Black_ no longer introduces quotes in f-string subexpressions on string boundaries
  ([ref])

- if _Black_ puts parenthesis around a single expression, it moves comments to the
  wrapped expression instead of after the brackets ([ref])

- `blackd` now returns the version of _Black_ in the response headers ([ref])

- `blackd` can now output the diff of formats on source code when the `X-Diff` header is
  provided ([ref])

## Version 19.3b0

- new option `--target-version` to control which Python versions _Black_-formatted code
  should target ([ref])

- deprecated `--py36` (use `--target-version=py36` instead) ([ref])

- _Black_ no longer normalizes numeric literals to include `_` separators ([ref])

- long `del` statements are now split into multiple lines ([ref])

- type comments are no longer mangled in function signatures

- improved performance of formatting deeply nested data structures ([ref])

- _Black_ now properly formats multiple files in parallel on Windows ([ref])

- _Black_ now creates cache files atomically which allows it to be used in parallel
  pipelines (like `xargs -P8`) ([ref])

- _Black_ now correctly indents comments in files that were previously formatted with
  tabs ([ref])

- `blackd` now supports CORS ([ref])

## Version 18.9b0

- numeric literals are now formatted by _Black_ ([ref], [ref], [ref], [ref]):
  - numeric literals are normalized to include `_` separators on Python 3.6+ code

  - added `--skip-numeric-underscore-normalization` to disable the above behavior and
    leave numeric underscores as they were in the input

  - code with `_` in numeric literals is recognized as Python 3.6+

  - most letters in numeric literals are lowercased (e.g., in `1e10`, `0x01`)

  - hexadecimal digits are always uppercased (e.g. `0xBADC0DE`)

- added `blackd`, see
  [its documentation](https://code.example.com/psf/black/blob/18.9b0/README.md#blackd) for
  more info ([ref])

- adjacent string literals are now correctly split into multiple lines ([ref])

- trailing comma is now added to single imports that don't fit on a line ([ref])

- cache is now populated when `--check` is successful for a file which speeds up
  consecutive checks of properly formatted unmodified files ([ref])

- whitespace at the beginning of the file is now removed ([ref])

- fixed mangling [pweave](http://mpastell.com/pweave/) and
  [Spyder IDE](https://www.spyder-ide.org/) special comments ([ref])

- fixed unstable formatting when unpacking big tuples ([ref])

- fixed parsing of `__future__` imports with renames ([ref])

- fixed scope of `# fmt: off` when directly preceding `yield` and other nodes ([ref])

- fixed formatting of lambda expressions with default arguments ([ref])

- fixed `async for` statements: _Black_ no longer breaks them into separate lines ([ref])

- note: the Vim plugin stopped registering `,=` as a default chord as it turned out to
  be a bad idea ([ref])

## Version 18.6b4

- hotfix: don't freeze when multiple comments directly precede `# fmt: off` ([ref])

## Version 18.6b3

- typing stub files (`.pyi`) now have blank lines added after constants ([ref])

- `# fmt: off` and `# fmt: on` are now much more dependable:
  - they now work also within bracket pairs ([ref])

  - they now correctly work across function/class boundaries ([ref])

  - they now work when an indentation block starts with empty lines or misaligned
    comments ([ref])

- made Click not fail on invalid environments; note that Click is right but the
  likelihood we'll need to access non-ASCII file paths when dealing with Python source
  code is low ([ref])

- fixed improper formatting of f-strings with quotes inside interpolated expressions
  ([ref])

- fixed unnecessary slowdown when long list literals where found in a file

- fixed unnecessary slowdown on AST nodes with very many siblings

- fixed cannibalizing backslashes during string normalization

- fixed a crash due to symbolic links pointing outside of the project directory ([ref])

## Version 18.6b2

- added `--config` ([ref])

- added `-h` equivalent to `--help` ([ref])

- fixed improper unmodified file caching when `-S` was used

- fixed extra space in string unpacking ([ref])

- fixed formatting of empty triple quoted strings ([ref])

- fixed unnecessary slowdown in comment placement calculation on lines without comments

## Version 18.6b1

- hotfix: don't output human-facing information on stdout ([ref])

- hotfix: don't output cake emoji on non-zero return code ([ref])

## Version 18.6b0

- added `--include` and `--exclude` ([ref])

- added `--skip-string-normalization` ([ref])

- added `--verbose` ([ref])

- the header output in `--diff` now actually conforms to the unified diff spec

- fixed long trivial assignments being wrapped in unnecessary parentheses ([ref])

- fixed unnecessary parentheses when a line contained multiline strings ([ref])

- fixed stdin handling not working correctly if an old version of Click was used ([ref])

- _Black_ now preserves line endings when formatting a file in place ([ref])

## Version 18.5b1

- added `--pyi` ([ref])

- added `--py36` ([ref])

- Python grammar pickle caches are stored with the formatting caches, making _Black_
  work in environments where site-packages is not user-writable ([ref])

- _Black_ now enforces a PEP 257 empty line after a class-level docstring (and/or
  fields) and the first method

- fixed invalid code produced when standalone comments were present in a trailer that
  was omitted from line splitting on a large expression ([ref])

- fixed optional parentheses being removed within `# fmt: off` sections ([ref])

- fixed invalid code produced when stars in very long imports were incorrectly wrapped
  in optional parentheses ([ref])

- fixed unstable formatting when inline comments were moved around in a trailer that was
  omitted from line splitting on a large expression ([ref])

- fixed extra empty line between a class declaration and the first method if no class
  docstring or fields are present ([ref])

- fixed extra empty line between a function signature and an inner function or inner
  class ([ref])

## Version 18.5b0

- call chains are now formatted according to the
  [fluent interfaces](https://en.wikipedia.org/wiki/Fluent_interface) style ([ref])

- data structure literals (tuples, lists, dictionaries, and sets) are now also always
  exploded like imports when they don't fit in a single line ([ref])

- slices are now formatted according to PEP 8 ([ref])

- parentheses are now also managed automatically on the right-hand side of assignments
  and return statements ([ref])

- math operators now use their respective priorities for delimiting multiline
  expressions ([ref])

- optional parentheses are now omitted on expressions that start or end with a bracket
  and only contain a single operator ([ref])

- empty parentheses in a class definition are now removed ([ref], [ref])

- string prefixes are now standardized to lowercase and `u` is removed on Python 3.6+
  only code and Python 2.7+ code with the `unicode_literals` future import ([ref], [ref],
  [ref])

- typing stub files (`.pyi`) are now formatted in a style that is consistent with PEP
  484 ([ref], [ref])

- progress when reformatting many files is now reported incrementally

- fixed trailers (content with brackets) being unnecessarily exploded into their own
  lines after a dedented closing bracket ([ref])

- fixed an invalid trailing comma sometimes left in imports ([ref])

- fixed non-deterministic formatting when multiple pairs of removable parentheses were
  used ([ref])

- fixed multiline strings being unnecessarily wrapped in optional parentheses in long
  assignments ([ref])

- fixed not splitting long from-imports with only a single name

- fixed Python 3.6+ file discovery by also looking at function calls with unpacking.
  This fixed non-deterministic formatting if trailing commas where used both in function
  signatures with stars and function calls with stars but the former would be
  reformatted to a single line.

- fixed crash on dealing with optional parentheses ([ref])

- fixed "is", "is not", "in", and "not in" not considered operators for splitting
  purposes

- fixed crash when dead symlinks where encountered

## Version 18.4a4

- don't populate the cache on `--check` ([ref])

## Version 18.4a3

- added a "cache"; files already reformatted that haven't changed on disk won't be
  reformatted again ([ref])

- `--check` and `--diff` are no longer mutually exclusive ([ref])

- generalized star expression handling, including double stars; this fixes
  multiplication making expressions "unsafe" for trailing commas ([ref])

- _Black_ no longer enforces putting empty lines behind control flow statements ([ref])

- _Black_ now splits imports like "Mode 3 + trailing comma" of isort ([ref])

- fixed comment indentation when a standalone comment closes a block ([ref], [ref])

- fixed standalone comments receiving extra empty lines if immediately preceding a
  class, def, or decorator ([ref], [ref])

- fixed `--diff` not showing entire path ([ref])

- fixed parsing of complex expressions after star and double stars in function calls
  ([ref])

- fixed invalid splitting on comma in lambda arguments ([ref])

- fixed missing splits of ternary expressions ([ref])

## Version 18.4a2

- fixed parsing of unaligned standalone comments ([ref], [ref])

- fixed placement of dictionary unpacking inside dictionary literals ([ref])

- Vim plugin now works on Windows, too

- fixed unstable formatting when encountering unnecessarily escaped quotes in a string
  ([ref])

## Version 18.4a1

- added `--quiet` ([ref])

- added automatic parentheses management ([ref])

- added [pre-commit](https://pre-commit.com) integration ([ref], [ref])

- fixed reporting on `--check` with multiple files ([ref], [ref])

- fixed removing backslash escapes from raw strings ([ref], [ref])

## Version 18.4a0

- added `--diff` ([ref])

- add line breaks before all delimiters, except in cases like commas, to better comply
  with PEP 8 ([ref])

- standardize string literals to use double quotes (almost) everywhere ([ref])

- fixed handling of standalone comments within nested bracketed expressions; _Black_
  will no longer produce super long lines or put all standalone comments at the end of
  the expression ([ref])

- fixed 18.3a4 regression: don't crash and burn on empty lines with trailing whitespace
  ([ref])

- fixed 18.3a4 regression: `# yapf: disable` usage as trailing comment would cause
  _Black_ to not emit the rest of the file ([ref])

- when CTRL+C is pressed while formatting many files, _Black_ no longer freaks out with
  a flurry of asyncio-related exceptions

- only allow up to two empty lines on module level and only single empty lines within
  functions ([ref])

## Version 18.3a4

- `# fmt: off` and `# fmt: on` are implemented ([ref])

- automatic detection of deprecated Python 2 forms of print statements and exec
  statements in the formatted file ([ref])

- use proper spaces for complex expressions in default values of typed function
  arguments ([ref])

- only return exit code 1 when --check is used ([ref])

- don't remove single trailing commas from square bracket indexing ([ref])

- don't omit whitespace if the previous factor leaf wasn't a math operator ([ref])

- omit extra space in kwarg unpacking if it's the first argument ([ref])

- omit extra space in
  [Sphinx auto-attribute comments](http://www.sphinx-doc.org/en/stable/ext/autodoc.html#directive-autoattribute)
  ([ref])

## Version 18.3a3

- don't remove single empty lines outside of bracketed expressions ([ref])

- added ability to pipe formatting from stdin to stdin ([ref])

- restored ability to format code with legacy usage of `async` as a name ([ref], [ref])

- even better handling of numpy-style array indexing ([ref], again)

## Version 18.3a2

- changed positioning of binary operators to occur at beginning of lines instead of at
  the end, following
  [a recent change to PEP 8]([ref])
  ([ref])

- ignore empty bracket pairs while splitting. This avoids very weirdly looking
  formattings ([ref], [ref])

- remove a trailing comma if there is a single argument to a call

- if top level functions were separated by a comment, don't put four empty lines after
  the upper function

- fixed unstable formatting of newlines with imports

- fixed unintentional folding of post scriptum standalone comments into last statement
  if it was a simple statement ([ref], [ref])

- fixed missing space in numpy-style array indexing ([ref])

- fixed spurious space after star-based unary expressions ([ref])

## Version 18.3a1

- added `--check`

- only put trailing commas in function signatures and calls if it's safe to do so. If
  the file is Python 3.6+ it's always safe, otherwise only safe if there are no `*args`
  or `**kwargs` used in the signature or call. ([ref])

- fixed invalid spacing of dots in relative imports ([ref], [ref])

- fixed invalid splitting after comma on unpacked variables in for-loops ([ref])

- fixed spurious space in parenthesized set expressions ([ref])

- fixed spurious space after opening parentheses and in default arguments ([ref], [ref])

- fixed spurious space after unary operators when the operand was a complex expression
  ([ref])

## Version 18.3a0

- first published version, Happy 🍰 Day 2018!

- alpha quality

- date-versioned (see: <https://calver.org/>)
