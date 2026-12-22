# S3 presigned URLs and POST forms

Choose a **URL** for one S3 operation, including a PUT of raw bytes. Choose a **POST form** for a multipart form upload with a size limit, allowed content type prefix, or key prefix.

Sign on the server with `S3Client` or `AsyncS3Client` in the bucket's region. Signing does not perform the S3 operation. Credential resolution may use the network. The recipient needs no AWS credentials.

| Helper | Expiry keyword | Default | Result |
| --- | --- | --- | --- |
| `presigned_*` | `expire_in` | 3,600 seconds | URL string |
| `presign_post` | `expires_in` | 3,600 seconds | `PresignedPost` with `url` and `fields` |

Use 1 to 604,800 seconds for URLs and a positive duration for POST. Temporary credentials can expire sooner. Authorize the requested operation, bucket and key or prefix before signing. Treat URLs and forms as reusable secrets until they expire. Avoid logging them.

## Presigned URLs

Inside an async function, choose the call you need. For sync code use `S3Client`, `with` and no `await`.

```python
from capo_s3 import AsyncS3Client

async with AsyncS3Client(region="us-east-1") as s3:
    download_url = await s3.presigned_get_object(
        "my-bucket", "reports/q1.csv", expire_in=600,
        response_content_disposition='attachment; filename="report.csv"',
    )
    upload_url = await s3.presigned_put_object(
        "my-bucket", "uploads/avatar.png", expire_in=600, content_type="image/png",
    )
```

| Method and required arguments | Recipient sends |
| --- | --- |
| `presigned_get_object(bucket, key)` | GET |
| `presigned_head_object(bucket, key)` | HEAD |
| `presigned_delete_object(bucket, key)` | DELETE |
| `presigned_put_object(bucket, key)` | PUT with raw bytes |
| `presigned_upload_part(bucket, key, part_number, upload_id)` | PUT with one part of an existing multipart upload |
| `presigned_list_object_versions(bucket)` | GET for a bucket listing. Use `prefix=` to narrow it |

The signer passes no `body` to either PUT helper. Send the recipient the URL and any required headers. Use the exact URL and HTTP method. For the PUT above, send the PNG bytes (`image_bytes`) with the signed `Content-Type` header.

```python
import httpx

async with httpx.AsyncClient() as http:
    response = await http.put(upload_url, content=image_bytes, headers={"Content-Type": "image/png"})
    response.raise_for_status()
```

If `content_type` is omitted, Capo leaves it unsigned. Capo strips checksum headers when presigning. Use a POST policy to enforce a file size range. For exact parameters, look up the presigning method itself with `op-doc`, for example `s3 presigned_put_object --async`.

## Presigned POST

This policy fixes the destination key and allows files from 1 byte through 1 MiB with a declared type starting with `image/`. Validate the actual file separately when its contents matter.

```python
from capo_s3 import AsyncS3Client, PresignedPost

async with AsyncS3Client(region="us-east-1") as s3:
    form: PresignedPost = await s3.presign_post(
        "my-bucket", "uploads/avatar", expires_in=600,
        conditions=[
            {"type": "starts-with", "field": "Content-Type", "prefix": "image/"},
            {"type": "content-length-range", "min": 1, "max": 1024**2},
        ],
    )
```

Return the form to the browser. Send every returned field unchanged, supply the open `Content-Type` **form field**, then append `file` last. Let the browser set the HTTP multipart boundary.

```javascript
async function upload(form, file) {
  const body = new FormData();
  for (const [name, value] of Object.entries(form.fields)) body.append(name, value);
  body.append("Content-Type", file.type);
  body.append("file", file);
  const response = await fetch(form.url, { method: "POST", body });
  if (!response.ok) throw new Error(`S3 upload failed (${response.status})`);
}
```

For a Python uploader, use `data=` for form fields and `files=` for the file.

```python
import httpx

async with httpx.AsyncClient() as http:
    response = await http.post(
        form["url"],
        data={**form["fields"], "Content-Type": "image/png"},
        files={"file": ("avatar.png", image_bytes, "image/png")},
    )
    response.raise_for_status()
```

## Adapt the policy

- **Fixed value.** Use `fields={"Content-Type": "image/png"}` or an `eq` condition such as `{"type": "eq", "field": "Content-Type", "value": "image/png"}`. Capo returns the field and pins its value. In this case send the returned fields as-is and omit the extra `Content-Type` field in either uploader.
- **Prefix.** A `starts-with` condition constrains a field the uploader supplies. Write the field name without a leading `$`. Use `PostCondition` from `capo_s3` for typed condition lists.
- **Uploader-chosen filename.** Pass `"uploads/user-42/${filename}"` as the key and add `{"type": "starts-with", "field": "key", "prefix": "uploads/user-42/"}`. This permits **any key under that prefix**. Use an exact server-chosen key when only one destination is authorized.
- **Reserved fields.** Let Capo set the bucket, key, policy and signing fields. The key prefix condition above is the exception. Append the file only when uploading.

For a cross-origin browser upload, check that the bucket's CORS rules allow the page origin, HTTP method and requested headers.

For a signature mismatch, compare the method, URL, bucket region, expiry and headers named in `X-Amz-SignedHeaders`. For a rejected POST, compare the actual form fields, expanded key and file size with the policy.
