"""Generated from Smithy shape ``com.amazonaws.ses#TemplateDoesNotExistException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element
from capo_ses.errors import ServiceError

if TYPE_CHECKING:
    import capo_ses.types.error_message
    import capo_ses.types.template_name


class TemplateDoesNotExistException_(TypedDict, closed=True):
    template_name: NotRequired["capo_ses.types.template_name.TemplateName"]
    message: NotRequired["capo_ses.types.error_message.ErrorMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TemplateDoesNotExistException_:
    out: TemplateDoesNotExistException_ = {}  # type: ignore[typeddict-item]
    child_template_name = el.find("TemplateName")
    if child_template_name is not None:
        out["template_name"] = str(child_template_name.text or "")
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class TemplateDoesNotExistException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ses#TemplateDoesNotExistException``."""

    code: str | None = "TemplateDoesNotExistException"

    def __init__(
        self,
        data: TemplateDoesNotExistException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TemplateDoesNotExistException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "TemplateDoesNotExistException":
        return cls(_deserialize_query(el), message, response=response)
