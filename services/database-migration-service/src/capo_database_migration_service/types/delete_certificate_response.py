"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.certificate


class DeleteCertificateResponse(TypedDict, closed=True):
    certificate: NotRequired[
        "capo_database_migration_service.types.certificate.Certificate"
    ]
    """<p>The Secure Sockets Layer (SSL) certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteCertificateResponse:
    out: DeleteCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Certificate") is not None:
        import capo_database_migration_service.types.certificate

        out["certificate"] = (
            capo_database_migration_service.types.certificate._deserialize_aws_json_1_1(
                data["Certificate"]
            )
        )
    return out
