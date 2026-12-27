---
"aws-sdk-s3": minor
---

feat(s3): ask S3 which parts it has when an upload resumes

`resume_upload` and `resume_upload_iter` now ask S3 which parts it already has, as the Java SDK does. Before, they went by the checkpoint alone, so any part sent after you last saved it was sent again. You don't need to change your code, and checkpoints you have already saved still work.

This needs the `s3:ListMultipartUploadParts` permission. Without it, or if S3 can't list the parts for another reason, the upload resumes from the checkpoint alone, as before.

Some S3-compatible stores, such as RustFS, don't list the checksums of the parts. There, an upload with a `checksum_algorithm` still sends the parts again that are missing from the checkpoint.
