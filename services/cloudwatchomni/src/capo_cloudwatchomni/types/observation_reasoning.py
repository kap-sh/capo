"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationReasoning``."""

from typing import TypeAlias

"""The explanation of how the correlated anomalies led to this observation, in one of two forms. It is either plain text, or a JSON array written as a string. In the array form, each element is an object with a statement, one sentence of the explanation, and anomalyIds, the identifiers of the anomalies that sentence is based on. The list of identifiers can be empty. The elements are in the order of the explanation, and the statements are not numbered. To tell the forms apart, parse the value as JSON: it is the array form only if it parses to an array of objects, each with a statement. Any other value is plain text, including text that starts with a bracket. The value can be empty. Sensitive customer content."""
ObservationReasoning: TypeAlias = str
