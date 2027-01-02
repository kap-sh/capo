"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeCertificatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.certificate_list
    import capo_database_migration_service.types.string


class DescribeCertificatesResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The pagination token.</p>"""
    certificates: NotRequired[
        "capo_database_migration_service.types.certificate_list.CertificateList"
    ]
    """<p>The Secure Sockets Layer (SSL) certificates associated with the replication instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCertificatesResponse:
    out: DescribeCertificatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("Certificates") is not None:
        import capo_database_migration_service.types.certificate_list

        out["certificates"] = (
            capo_database_migration_service.types.certificate_list._deserialize_aws_json_1_1(
                data["Certificates"]
            )
        )
    return out
