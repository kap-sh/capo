---
"aws-sdk-s3-control": minor
---

feat(s3-control)!: remove two errors that were never raised

`ChecksumMismatch` and `ChecksumUnavailable` are gone from `capo_s3_control.errors`. Nothing in this package could raise them, so if you import or catch them, you can delete that code. `capo_s3` still has both.
