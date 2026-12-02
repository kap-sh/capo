"""Generated from Smithy shape ``com.amazonaws.sts#InvalidWorkloadIdentityConfigurationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import ServiceError

if TYPE_CHECKING:
    import capo_sts.types.invalid_workload_identity_configuration_message
    import capo_sts.types.invalid_workload_identity_configuration_reason


class InvalidWorkloadIdentityConfigurationException_(TypedDict, closed=True):
    message: "capo_sts.types.invalid_workload_identity_configuration_message.invalidWorkloadIdentityConfigurationMessage"
    reason: "capo_sts.types.invalid_workload_identity_configuration_reason.invalidWorkloadIdentityConfigurationReason"
    """<p>Why Amazon Web Services STS can't issue the context. The value is one of the following:</p> <ul> <li> <p> <code>unrenderableTemplate</code> – Amazon Web Services STS can't build a valid workload identifier. For example, the template uses a condition key that isn't available for the request or that has more than one value, a value isn't a valid path segment, or the domain of the workload identity provider isn't a valid trust domain.</p> </li> <li> <p> <code>identifierTooLarge</code> – The workload identifier is longer than 256 characters.</p> </li> <li> <p> <code>caseOnlyDuplicateTagKeys</code> – The template has tag keys that differ only in case.</p> </li> <li> <p> <code>unsupportedTagKeyCharacters</code> – A tag key on the template contains a character that Amazon Web Services STS doesn't support.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: InvalidWorkloadIdentityConfigurationException_,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Message", str(value["message"])))
    import capo_sts.types.invalid_workload_identity_configuration_reason

    capo_sts.types.invalid_workload_identity_configuration_reason.serialize_query(
        value["reason"], pairs, f"{key_prefix}reason"
    )


def deserialize_query(el: Element) -> InvalidWorkloadIdentityConfigurationException_:
    out: InvalidWorkloadIdentityConfigurationException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    else:
        out["message"] = ""
    child_reason = el.find("reason")
    if child_reason is not None:
        import capo_sts.types.invalid_workload_identity_configuration_reason

        out["reason"] = (
            capo_sts.types.invalid_workload_identity_configuration_reason.deserialize_query(
                child_reason
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_sts.types.invalid_workload_identity_configuration_reason.invalidWorkloadIdentityConfigurationReason",
            "",
        )
    return out


class InvalidWorkloadIdentityConfigurationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sts#InvalidWorkloadIdentityConfigurationException``."""

    code: str | None = "InvalidWorkloadIdentityConfigurationException"

    def __init__(
        self,
        data: InvalidWorkloadIdentityConfigurationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidWorkloadIdentityConfigurationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidWorkloadIdentityConfigurationException":
        return cls(deserialize_query(el), message, response=response)
