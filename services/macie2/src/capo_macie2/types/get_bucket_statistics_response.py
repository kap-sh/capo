"""Generated from Smithy shape ``com.amazonaws.macie2#GetBucketStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.bucket_count_by_effective_permission
    import capo_macie2.types.bucket_count_by_encryption_type
    import capo_macie2.types.bucket_count_by_shared_access_type
    import capo_macie2.types.bucket_count_policy_allows_unencrypted_object_uploads
    import capo_macie2.types.bucket_statistics_by_sensitivity
    import capo_macie2.types.object_level_statistics


class GetBucketStatisticsResponse(TypedDict, closed=True):
    bucket_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets.</p>"""
    bucket_count_by_effective_permission: NotRequired[
        "capo_macie2.types.bucket_count_by_effective_permission.BucketCountByEffectivePermission"
    ]
    """<p>The total number of buckets that are publicly accessible due to a combination of permissions settings for each bucket.</p>"""
    bucket_count_by_encryption_type: NotRequired[
        "capo_macie2.types.bucket_count_by_encryption_type.BucketCountByEncryptionType"
    ]
    """<p>The total number of buckets whose settings do or don't specify default server-side encryption behavior for objects that are added to the buckets.</p>"""
    bucket_count_by_object_encryption_requirement: NotRequired[
        "capo_macie2.types.bucket_count_policy_allows_unencrypted_object_uploads.BucketCountPolicyAllowsUnencryptedObjectUploads"
    ]
    """<p>The total number of buckets whose bucket policies do or don't require server-side encryption of objects when objects are added to the buckets.</p>"""
    bucket_count_by_shared_access_type: NotRequired[
        "capo_macie2.types.bucket_count_by_shared_access_type.BucketCountBySharedAccessType"
    ]
    """<p>The total number of buckets that are or aren't shared with other Amazon Web Services accounts, Amazon CloudFront origin access identities (OAIs), or CloudFront origin access controls (OACs).</p>"""
    bucket_statistics_by_sensitivity: NotRequired[
        "capo_macie2.types.bucket_statistics_by_sensitivity.BucketStatisticsBySensitivity"
    ]
    """<p>The aggregated sensitive data discovery statistics for the buckets. If automated sensitive data discovery is currently disabled for your account, the value for most statistics is 0.</p>"""
    classifiable_object_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects that Amazon Macie can analyze in the buckets. These objects use a supported storage class and have a file name extension for a supported file or storage format.</p>"""
    classifiable_size_in_bytes: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of all the objects that Amazon Macie can analyze in the buckets. These objects use a supported storage class and have a file name extension for a supported file or storage format.</p> <p>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object in the buckets. This value doesn't reflect the storage size of all versions of all applicable objects in the buckets.</p>"""
    last_updated: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or object metadata from Amazon S3 for the buckets.</p>"""
    object_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects in the buckets.</p>"""
    size_in_bytes: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of the buckets.</p> <p>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each object in the buckets. This value doesn't reflect the storage size of all versions of the objects in the buckets.</p>"""
    size_in_bytes_compressed: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the buckets.</p> <p>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object in the buckets. This value doesn't reflect the storage size of all versions of the applicable objects in the buckets.</p>"""
    unclassifiable_object_count: NotRequired[
        "capo_macie2.types.object_level_statistics.ObjectLevelStatistics"
    ]
    """<p>The total number of objects that Amazon Macie can't analyze in the buckets. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format.</p>"""
    unclassifiable_object_size_in_bytes: NotRequired[
        "capo_macie2.types.object_level_statistics.ObjectLevelStatistics"
    ]
    """<p>The total storage size, in bytes, of the objects that Amazon Macie can't analyze in the buckets. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBucketStatisticsResponse:
    out: GetBucketStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("bucketCount") is not None:
        out["bucket_count"] = data["bucketCount"]
    if data.get("bucketCountByEffectivePermission") is not None:
        import capo_macie2.types.bucket_count_by_effective_permission

        out["bucket_count_by_effective_permission"] = (
            capo_macie2.types.bucket_count_by_effective_permission._deserialize_json(
                data["bucketCountByEffectivePermission"]
            )
        )
    if data.get("bucketCountByEncryptionType") is not None:
        import capo_macie2.types.bucket_count_by_encryption_type

        out["bucket_count_by_encryption_type"] = (
            capo_macie2.types.bucket_count_by_encryption_type._deserialize_json(
                data["bucketCountByEncryptionType"]
            )
        )
    if data.get("bucketCountByObjectEncryptionRequirement") is not None:
        import capo_macie2.types.bucket_count_policy_allows_unencrypted_object_uploads

        out["bucket_count_by_object_encryption_requirement"] = (
            capo_macie2.types.bucket_count_policy_allows_unencrypted_object_uploads._deserialize_json(
                data["bucketCountByObjectEncryptionRequirement"]
            )
        )
    if data.get("bucketCountBySharedAccessType") is not None:
        import capo_macie2.types.bucket_count_by_shared_access_type

        out["bucket_count_by_shared_access_type"] = (
            capo_macie2.types.bucket_count_by_shared_access_type._deserialize_json(
                data["bucketCountBySharedAccessType"]
            )
        )
    if data.get("bucketStatisticsBySensitivity") is not None:
        import capo_macie2.types.bucket_statistics_by_sensitivity

        out["bucket_statistics_by_sensitivity"] = (
            capo_macie2.types.bucket_statistics_by_sensitivity._deserialize_json(
                data["bucketStatisticsBySensitivity"]
            )
        )
    if data.get("classifiableObjectCount") is not None:
        out["classifiable_object_count"] = data["classifiableObjectCount"]
    if data.get("classifiableSizeInBytes") is not None:
        out["classifiable_size_in_bytes"] = data["classifiableSizeInBytes"]
    if data.get("lastUpdated") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["last_updated"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["lastUpdated"]
        )
    if data.get("objectCount") is not None:
        out["object_count"] = data["objectCount"]
    if data.get("sizeInBytes") is not None:
        out["size_in_bytes"] = data["sizeInBytes"]
    if data.get("sizeInBytesCompressed") is not None:
        out["size_in_bytes_compressed"] = data["sizeInBytesCompressed"]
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
    return out
