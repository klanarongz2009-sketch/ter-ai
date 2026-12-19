# Security Policy

TER-AI is an independently maintained project. This policy explains which releases receive security fixes and how to report a suspected vulnerability safely.

## Supported Versions

The version in this table is the **Python package / repository release version** (for example, `terai --version`). It is not a TER-AI model identifier such as TERAI1 or TERAI1SML.

| Version | Security updates |
| --- | --- |
| 0.19.x (latest 0.19 patch release) | Supported |
| 0.18.x and earlier | Not supported |

The current published release is **v0.19.0**. Use the latest available patch release in the supported line. The `main` branch is the development branch; fixes may land there before a release is published.

This is a best-effort policy for a pre-1.0, one-person project. There is no guarantee that every issue can be fixed or that older releases will receive backported fixes. If a vulnerability affects an older release, upgrade to the latest supported release before asking for further help. The support table may change when a new release line is published.

## Reporting a Vulnerability

**Please report suspected security vulnerabilities privately. Do not open a public GitHub issue, discussion, pull request, or social-media post containing vulnerability details.**

Use GitHub's private vulnerability reporting form:

**[Report a vulnerability privately](https://github.com/klanarongz2009-sketch/ter-ai/security/advisories/new)**

If GitHub does not let you submit a report, do not publish the details publicly. Use a private contact method listed on the repository maintainer's GitHub profile instead.

When possible, include:

- The affected TER-AI version, branch, component, and operating environment.
- A concise description of the security impact and the conditions needed to reproduce it.
- A minimal proof of concept or safe reproduction steps, without accessing other people's data or systems.
- Relevant, sanitized logs and configuration details. Remove bot tokens, API keys, passwords, chat IDs, personal data, and other secrets.

If a token or credential has been exposed, revoke or rotate it immediately. Do not attach live credentials to a report.

### What is in scope

Reports are welcome for security weaknesses in code maintained in this repository, including:

- The Python package, command-line interface, intent router, Chat, and model integrations.
- Tagentic's workspace file access, tool permissions, approval flow, memory handling, and command execution.
- The Tagentic Telegram bridge, including owner/public-mode separation, token handling, and session or log handling.
- The browser demo and the repository's GitHub Actions workflows.

TER-AI also uses optional third-party libraries, model weights, and external services. A vulnerability confined to an upstream dependency, model, hosting service, or platform should also be reported to its respective maintainer. If TER-AI's integration creates or materially increases the risk, please report that integration issue here as well.

Do not test against systems, accounts, bots, or data that you do not own or have explicit permission to assess. Do not disrupt the hosted bot or service, access another user's private information, or publish a working exploit while a report is being reviewed.



### Tagentic execution boundary

Tagentic's approval prompts are a user-consent safeguard, not an operating-system sandbox. File tools resolve paths inside the selected workspace, but the workspace is not a jail for processes started by `run_python` or `run_shell`. Those processes run with the permissions of the account running TER-AI and may be able to access resources outside the workspace. The `--yes` option bypasses interactive confirmation for gated actions. Use it only in a trusted environment with tasks and inputs you control; do not treat it as a safe mode for untrusted prompts, files, or model output. Keep the process account least-privileged and do not run Tagentic with elevated privileges unless strictly necessary.

### Acknowledgement, updates, and resolution

There is **no guaranteed response or remediation time**. TER-AI is maintained by one person who may be unavailable for extended periods; a report may remain unread until the maintainer is able to access the project. Automated issue and discussion bots are not the maintainer and do not triage private security reports.

When the maintainer is available, the report will be reviewed and, where possible, its receipt and status will be communicated through the private advisory. Please keep follow-up details in that private thread.

- **If accepted:** the maintainer will assess severity, work on a fix or mitigation where feasible, and coordinate disclosure through the advisory. A fixed release or other user-facing notice will be published when practical. Reporter credit may be given with the reporter's permission.
- **If declined or not reproducible:** the maintainer will explain the decision and available evidence where practical. A report may be closed if it is outside the project's control, lacks enough information, or is not a security vulnerability.
- **If urgent action is needed:** the affected feature, service, or repository may be disabled or taken down when the maintainer becomes available, including before a full investigation is complete.

Please allow time for review and avoid public disclosure until the maintainer has had a reasonable opportunity to respond and coordinate a fix. This project cannot promise a particular disclosure date.

## Important limitations

TER-AI is a pre-1.0 independent project and may pause, change, or close. Security support is best effort, not a service-level commitment. Read [PROJECT_NOTICE.md](PROJECT_NOTICE.md) for maintainer availability, project continuity, and other limitations.

The supported-version table concerns TER-AI's repository/package releases only. Optional components may have separate lifecycle notices, and third-party code, model weights, datasets, and online services remain subject to their own maintainers, terms, and security processes. See [README.md](README.md), [NOTICE](NOTICE), and [DATA_LICENSE](DATA_LICENSE) for component and dependency context.
