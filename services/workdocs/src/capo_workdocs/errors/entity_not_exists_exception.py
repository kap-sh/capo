"""Generated from Smithy shape ``com.amazonaws.workdocs#EntityNotExistsException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_workdocs.errors import ServiceError

if TYPE_CHECKING:
    import capo_workdocs.types.entity_id_list
    import capo_workdocs.types.error_message_type


class EntityNotExistsException_(TypedDict, closed=True):
    message: NotRequired["capo_workdocs.types.error_message_type.ErrorMessageType"]
    entity_ids: NotRequired["capo_workdocs.types.entity_id_list.EntityIdList"]
    """<p>The IDs of the non-existent resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EntityNotExistsException_:
    out: EntityNotExistsException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("EntityIds") is not None:
        import capo_workdocs.types.entity_id_list

        out["entity_ids"] = capo_workdocs.types.entity_id_list._deserialize_json(
            data["EntityIds"]
        )
    return out


class EntityNotExistsException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workdocs#EntityNotExistsException``."""

    code: str | None = "EntityNotExistsException"

    def __init__(
        self,
        data: EntityNotExistsException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="EntityNotExistsException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "EntityNotExistsException":
        return cls(_deserialize_json(data), message, response=response)
