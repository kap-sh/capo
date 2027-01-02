"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ImportCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.certificate


class ImportCertificateResponse(TypedDict, closed=True):
    certificate: NotRequired[
        "capo_database_migration_service.types.certificate.Certificate"
    ]
    """<p>The certificate to be uploaded.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportCertificateResponse:
    out: ImportCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Certificate") is not None:
        import capo_database_migration_service.types.certificate

        out["certificate"] = (
            capo_database_migration_service.types.certificate._deserialize_aws_json_1_1(
                data["Certificate"]
            )
        )
    return out
