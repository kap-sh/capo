"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AmountValue``."""

from typing import TypeAlias

"""The numeric value of a monetary amount, as a plain decimal string. Bounded to what the service can persist: DynamoDB stores a Number with at most 38 significant digits and rejects anything longer, so an unbounded value fails at the write with a 400 rather than at the API boundary. At most 18 integer digits and 18 decimal places keeps every accepted value inside that limit. Scientific notation is not accepted. This shape is shared by request and response amounts, so it is deliberately no tighter than the storage limit — the per-operation decimal-place and maximum-value rules callers must satisfy are enforced by the service on the request path only."""
AmountValue: TypeAlias = str
