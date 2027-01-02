"""Generated from Smithy shape ``com.amazonaws.macie2#BucketMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__integer
    import capo_macie2.types.__list_of_key_value_pair
    import capo_macie2.types.__long
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.allows_unencrypted_object_uploads
    import capo_macie2.types.automated_discovery_monitoring_status
    import capo_macie2.types.bucket_metadata_error_code
    import capo_macie2.types.bucket_public_access
    import capo_macie2.types.bucket_server_side_encryption
    import capo_macie2.types.job_details
    import capo_macie2.types.object_count_by_encryption_type
    import capo_macie2.types.object_level_statistics
    import capo_macie2.types.replication_details
    import capo_macie2.types.shared_access


class BucketMetadata(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that owns the bucket.</p>"""
    allows_unencrypted_object_uploads: NotRequired[
        "capo_macie2.types.allows_unencrypted_object_uploads.AllowsUnencryptedObjectUploads"
    ]
    """<p>Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are added to the bucket. Possible values are:</p> <ul><li><p>FALSE - The bucket policy requires server-side encryption of new objects. PutObject requests must include a valid server-side encryption header.</p></li> <li><p>TRUE - The bucket doesn't have a bucket policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy exists, it doesn't require PutObject requests to include a valid server-side encryption header.</p></li> <li><p>UNKNOWN - Amazon Macie can't determine whether the bucket policy requires server-side encryption of new objects.</p></li></ul> <p>Valid server-side encryption headers are: x-amz-server-side-encryption with a value of AES256 or aws:kms, and x-amz-server-side-encryption-customer-algorithm with a value of AES256.</p>"""
    automated_discovery_monitoring_status: NotRequired[
        "capo_macie2.types.automated_discovery_monitoring_status.AutomatedDiscoveryMonitoringStatus"
    ]
    """<p>Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket. Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED.</p>"""
    bucket_arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the bucket.</p>"""
    bucket_created_at: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the bucket was created. This value can also indicate when changes such as edits to the bucket's policy were most recently made to the bucket.</p>"""
    bucket_name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the bucket.</p>"""
    classifiable_object_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format.</p>"""
    classifiable_size_in_bytes: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of the objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format.</p> <p>If versioning is enabled for the bucket, Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket.</p>"""
    error_code: NotRequired[
        "capo_macie2.types.bucket_metadata_error_code.BucketMetadataErrorCode"
    ]
    """<p>The code for an error or issue that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. Possible values are:</p> <ul><li><p>ACCESS_DENIED - Macie doesn't have permission to retrieve the information. For example, the bucket has a restrictive bucket policy and Amazon S3 denied the request.</p></li> <li><p>BUCKET_COUNT_EXCEEDS_QUOTA - Retrieving and processing the information would exceed the quota for the number of buckets that Macie monitors for an account (10,000).</p></li></ul> <p>If this value is null, Macie was able to retrieve and process the information.</p>"""
    error_message: NotRequired["capo_macie2.types.__string.__string"]
    """<p>A brief description of the error or issue (errorCode) that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. This value is null if Macie was able to retrieve and process the information.</p>"""
    job_details: NotRequired["capo_macie2.types.job_details.JobDetails"]
    """<p>Specifies whether any one-time or recurring classification jobs are configured to analyze objects in the bucket, and, if so, the details of the job that ran most recently.</p>"""
    last_automated_discovery_time: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently analyzed objects in the bucket while performing automated sensitive data discovery. This value is null if this analysis hasn't occurred.</p>"""
    last_updated: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or object metadata from Amazon S3 for the bucket.</p>"""
    object_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects in the bucket.</p>"""
    object_count_by_encryption_type: NotRequired[
        "capo_macie2.types.object_count_by_encryption_type.ObjectCountByEncryptionType"
    ]
    """<p>The total number of objects in the bucket, grouped by server-side encryption type. This includes a grouping that reports the total number of objects that aren't encrypted or use client-side encryption.</p>"""
    public_access: NotRequired[
        "capo_macie2.types.bucket_public_access.BucketPublicAccess"
    ]
    """<p>Specifies whether the bucket is publicly accessible due to the combination of permissions settings that apply to the bucket, and provides information about those settings.</p>"""
    region: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services Region that hosts the bucket.</p>"""
    replication_details: NotRequired[
        "capo_macie2.types.replication_details.ReplicationDetails"
    ]
    """<p>Specifies whether the bucket is configured to replicate one or more objects to buckets for other Amazon Web Services accounts and, if so, which accounts.</p>"""
    sensitivity_score: NotRequired["capo_macie2.types.__integer.__integer"]
    """<p>The sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive).</p><p>If automated sensitive data discovery has never been enabled for your account or it's been disabled for your organization or standalone account for more than 30 days, possible values are: 1, the bucket is empty; or, 50, the bucket stores objects but it's been excluded from recent analyses.</p>"""
    server_side_encryption: NotRequired[
        "capo_macie2.types.bucket_server_side_encryption.BucketServerSideEncryption"
    ]
    """<p>The default server-side encryption settings for the bucket.</p>"""
    shared_access: NotRequired["capo_macie2.types.shared_access.SharedAccess"]
    """<p>Specifies whether the bucket is shared with another Amazon Web Services account, an Amazon CloudFront origin access identity (OAI), or a CloudFront origin access control (OAC). Possible values are:</p> <ul><li><p>EXTERNAL - The bucket is shared with one or more of the following or any combination of the following: a CloudFront OAI, a CloudFront OAC, or an Amazon Web Services account that isn't part of your Amazon Macie organization.</p></li> <li><p>INTERNAL - The bucket is shared with one or more Amazon Web Services accounts that are part of your Amazon Macie organization. It isn't shared with a CloudFront OAI or OAC.</p></li> <li><p>NOT_SHARED - The bucket isn't shared with another Amazon Web Services account, a CloudFront OAI, or a CloudFront OAC.</p></li> <li><p>UNKNOWN - Amazon Macie wasn't able to evaluate the shared access settings for the bucket.</p></li></ul> <p>An <i>Amazon Macie organization</i> is a set of Macie accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation.</p>"""
    size_in_bytes: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of the bucket.</p> <p>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each object in the bucket. This value doesn't reflect the storage size of all versions of each object in the bucket.</p>"""
    size_in_bytes_compressed: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the bucket.</p> <p>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket.</p>"""
    tags: NotRequired["capo_macie2.types.__list_of_key_value_pair.__listOfKeyValuePair"]
    """<p>An array that specifies the tags (keys and values) that are associated with the bucket.</p>"""
    unclassifiable_object_count: NotRequired[
        "capo_macie2.types.object_level_statistics.ObjectLevelStatistics"
    ]
    """<p>The total number of objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format.</p>"""
    unclassifiable_object_size_in_bytes: NotRequired[
        "capo_macie2.types.object_level_statistics.ObjectLevelStatistics"
    ]
    """<p>The total storage size, in bytes, of the objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format.</p>"""
    versioning: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether versioning is enabled for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketMetadata:
    out: BucketMetadata = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("allowsUnencryptedObjectUploads") is not None:
        import capo_macie2.types.allows_unencrypted_object_uploads

        out["allows_unencrypted_object_uploads"] = (
            capo_macie2.types.allows_unencrypted_object_uploads._deserialize_json(
                data["allowsUnencryptedObjectUploads"]
            )
        )
    if data.get("automatedDiscoveryMonitoringStatus") is not None:
        import capo_macie2.types.automated_discovery_monitoring_status

        out["automated_discovery_monitoring_status"] = (
            capo_macie2.types.automated_discovery_monitoring_status._deserialize_json(
                data["automatedDiscoveryMonitoringStatus"]
            )
        )
    if data.get("bucketArn") is not None:
        out["bucket_arn"] = data["bucketArn"]
    if data.get("bucketCreatedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["bucket_created_at"] = (
            capo_macie2.types.__timestamp_iso8601._deserialize_json(
                data["bucketCreatedAt"]
            )
        )
    if data.get("bucketName") is not None:
        out["bucket_name"] = data["bucketName"]
    if data.get("classifiableObjectCount") is not None:
        out["classifiable_object_count"] = data["classifiableObjectCount"]
    if data.get("classifiableSizeInBytes") is not None:
        out["classifiable_size_in_bytes"] = data["classifiableSizeInBytes"]
    if data.get("errorCode") is not None:
        import capo_macie2.types.bucket_metadata_error_code

        out["error_code"] = (
            capo_macie2.types.bucket_metadata_error_code._deserialize_json(
                data["errorCode"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("jobDetails") is not None:
        import capo_macie2.types.job_details

        out["job_details"] = capo_macie2.types.job_details._deserialize_json(
            data["jobDetails"]
        )
    if data.get("lastAutomatedDiscoveryTime") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["last_automated_discovery_time"] = (
            capo_macie2.types.__timestamp_iso8601._deserialize_json(
                data["lastAutomatedDiscoveryTime"]
            )
        )
    if data.get("lastUpdated") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["last_updated"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["lastUpdated"]
        )
    if data.get("objectCount") is not None:
        out["object_count"] = data["objectCount"]
    if data.get("objectCountByEncryptionType") is not None:
        import capo_macie2.types.object_count_by_encryption_type

        out["object_count_by_encryption_type"] = (
            capo_macie2.types.object_count_by_encryption_type._deserialize_json(
                data["objectCountByEncryptionType"]
            )
        )
    if data.get("publicAccess") is not None:
        import capo_macie2.types.bucket_public_access

        out["public_access"] = capo_macie2.types.bucket_public_access._deserialize_json(
            data["publicAccess"]
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("replicationDetails") is not None:
        import capo_macie2.types.replication_details

        out["replication_details"] = (
            capo_macie2.types.replication_details._deserialize_json(
                data["replicationDetails"]
            )
        )
    if data.get("sensitivityScore") is not None:
        out["sensitivity_score"] = data["sensitivityScore"]
    if data.get("serverSideEncryption") is not None:
        import capo_macie2.types.bucket_server_side_encryption

        out["server_side_encryption"] = (
            capo_macie2.types.bucket_server_side_encryption._deserialize_json(
                data["serverSideEncryption"]
            )
        )
    if data.get("sharedAccess") is not None:
        import capo_macie2.types.shared_access

        out["shared_access"] = capo_macie2.types.shared_access._deserialize_json(
            data["sharedAccess"]
        )
    if data.get("sizeInBytes") is not None:
        out["size_in_bytes"] = data["sizeInBytes"]
    if data.get("sizeInBytesCompressed") is not None:
        out["size_in_bytes_compressed"] = data["sizeInBytesCompressed"]
    if data.get("tags") is not None:
        import capo_macie2.types.__list_of_key_value_pair

        out["tags"] = capo_macie2.types.__list_of_key_value_pair._deserialize_json(
            data["tags"]
        )
    if data.get("unclassifiableObjectCount") is not None:
        import capo_macie2.types.object_level_statistics

        out["unclassifiable_object_count"] = (
            capo_macie2.types.object_level_statistics._deserialize_json(
                data["unclassifiableObjectCount"]
            )
        )
    if data.get("unclassifiableObjectSizeInBytes") is not None:
        import capo_macie2.types.object_level_statistics

        out["unclassifiable_object_size_in_bytes"] = (
            capo_macie2.types.object_level_statistics._deserialize_json(
                data["unclassifiableObjectSizeInBytes"]
            )
        )
    if data.get("versioning") is not None:
        out["versioning"] = data["versioning"]
    return out
