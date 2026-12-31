# Accessibility

TER-AI aims to make its documentation, command-line tools, and browser demonstrations usable by as many people as practical. Accessibility is an ongoing project responsibility; this statement describes the current intent and known limitations, not a claim of full conformance or a completed accessibility audit.

## Supported interaction surfaces

- **Command line:** The intent router accepts text input and returns text output. The core router does not require a graphical interface.
- **Documentation:** Project documentation is provided primarily as Markdown in the repository. Headings, lists, tables, and code examples should use meaningful structure.
- **Browser demo:** A browser-based demonstration is available at [TER-AI Web Demo](https://klanarongz2009-sketch.github.io/ter-ai/). Its keyboard and screen-reader behaviour has not yet been comprehensively audited.

## Current limitations

- The project has not published a formal WCAG conformance assessment.
- Screen-reader announcements, keyboard-only operation, focus order, contrast, text resizing, and reduced-motion behaviour of the browser demo require further testing.
- Terminal accessibility depends partly on the user's terminal emulator, shell, fonts, and assistive technology.
- Speech and other optional components may have different accessibility characteristics from the core text router.

Do not assume that every optional component or third-party interface has the same accessibility support as the core package.

## Reporting an accessibility barrier

Please open a GitHub Issue at [TER-AI Issues](https://github.com/klanarongz2009-sketch/ter-ai/issues) with the title prefix **[Accessibility]**. Include, if possible:

- The page, command, component, or documentation section affected.
- The operating system, browser or terminal, and assistive technology involved (if applicable).
- What you were trying to do and what prevented you from completing it.
- A minimal reproduction or screenshot, after removing personal or sensitive information.

You do not need to disclose a disability or other personal medical information to report a barrier. For security vulnerabilities, use the private process in [SECURITY.md](SECURITY.md), not a public issue.

## Planned improvements

The project welcomes reproducible reports and contributions that improve semantic structure, keyboard access, focus visibility, contrast, readable error messages, and compatibility with assistive technologies. Please discuss substantial changes in an issue before beginning work.

## Contact and response expectations

TER-AI is independently maintained by one person. Responses may take days or weeks, and there is no guaranteed response time. See [PROJECT_NOTICE.md](PROJECT_NOTICE.md).
