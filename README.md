# USTP-Secure-exploration-20260613

This repo is a learning experiment by Steven Li based on [x1colegal/USTP-Secure](https://github.com/x1colegal/USTP-Secure).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `test_packet.py` – one new file with about 50 lines of unit tests.
- Tests cover packet creation, serialization/deserialization roundtrip, maximum and empty payloads, and malformed input handling (short buffers, bad magic, payload size mismatch).
- The tests use Python's built-in `unittest` module. No new dependencies.
- The change passed the smoke test: install succeeded, tests passed, and no Semgrep findings were reported.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/x1colegal/USTP-Secure).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.



## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: x1colegal/USTP-Secure
Upstream commit at fork time: e3ef2c4727a676cbb1bdec386680ddf092ec36a7
