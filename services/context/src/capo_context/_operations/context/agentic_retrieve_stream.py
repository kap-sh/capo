"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStream``."""

from __future__ import annotations

from typing import TYPE_CHECKING

import zapros

import capo_context._protocol.eventstream
from capo_context._services._pipeline import AsyncOperationOptions, OperationOptions

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_stream_request
    import capo_context.types.agentic_retrieve_stream_response


def agentic_retrieve_stream(
    options: OperationOptions,
    input: capo_context.types.agentic_retrieve_stream_request.AgenticRetrieveStreamRequest,
) -> tuple[
    capo_context.types.agentic_retrieve_stream_response.AgenticRetrieveStreamResponse,
    zapros.Response,
]:
    raise NotImplementedError("event stream output is not yet supported")


async def async_agentic_retrieve_stream(
    options: AsyncOperationOptions,
    input: capo_context.types.agentic_retrieve_stream_request.AgenticRetrieveStreamRequest,
) -> tuple[
    capo_context.types.agentic_retrieve_stream_response.AgenticRetrieveStreamResponse,
    zapros.Response,
]:
    raise NotImplementedError("event stream output is not yet supported")
