# Scenario matrix

| Scenario | Example changed file | Why it matters | Demo-selected Bazel targets |
| --- | --- | --- | --- |
| Leaf app change | `app/greet.py` | A narrow leaf change should not force every target to run | `//app:greet_cli`, `//tests:greet_cli_test` |
| Shared library change | `lib/messages.py` | Shared dependency fans out into downstream binaries and tests | `//lib:messages`, `//lib:formatter`, `//app:hello_cli`, `//app:greet_cli`, `//tests:messages_test`, `//tests:formatter_test`, `//tests:greet_cli_test` |
| Full repo fallback | multiple or uncertain files | Safety-first fallback when scope is ambiguous | `//lib:messages`, `//lib:formatter`, `//app:hello_cli`, `//app:greet_cli`, `//tests:unit` |

## Notes

- These target selections are **manual MVP choices** for demonstration.
- They are not produced by automatic changed-target analysis.
- Caching is intentionally excluded from this version of the demo.
