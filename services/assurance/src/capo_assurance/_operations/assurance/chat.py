"""Generated from Smithy shape ``com.amazonaws.assurance#Chat``."""

from __future__ import annotations

from typing import TYPE_CHECKING

import zapros

import capo_assurance._protocol.eventstream
from capo_assurance._services._pipeline import AsyncOperationOptions, OperationOptions

if TYPE_CHECKING:
    import capo_assurance.types.chat_input
    import capo_assurance.types.chat_output


def chat(
    options: OperationOptions, input: capo_assurance.types.chat_input.ChatInput
) -> tuple[capo_assurance.types.chat_output.ChatOutput, zapros.Response]:
    raise NotImplementedError("event stream output is not yet supported")


async def async_chat(
    options: AsyncOperationOptions, input: capo_assurance.types.chat_input.ChatInput
) -> tuple[capo_assurance.types.chat_output.ChatOutput, zapros.Response]:
    raise NotImplementedError("event stream output is not yet supported")
