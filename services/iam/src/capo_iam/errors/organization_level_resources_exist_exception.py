"""Generated from Smithy shape ``com.amazonaws.iam#OrganizationLevelResourcesExistException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.exception_message


class OrganizationLevelResourcesExistException_(TypedDict, closed=True):
    message: NotRequired["capo_iam.types.exception_message.ExceptionMessage"]


# --- awsQuery ser/de ---
def serialize_query(
    value: OrganizationLevelResourcesExistException_,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "message" in value:
        pairs.append((f"{key_prefix}Message", str(value["message"])))


def deserialize_query(el: Element) -> OrganizationLevelResourcesExistException_:
    out: OrganizationLevelResourcesExistException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class OrganizationLevelResourcesExistException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#OrganizationLevelResourcesExistException``."""

    code: str | None = "OrganizationLevelResourcesExistException"

    def __init__(
        self,
        data: OrganizationLevelResourcesExistException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="OrganizationLevelResourcesExistException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "OrganizationLevelResourcesExistException":
        return cls(deserialize_query(el), message, response=response)
