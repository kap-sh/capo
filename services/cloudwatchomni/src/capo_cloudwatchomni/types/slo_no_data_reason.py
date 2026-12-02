"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloNoDataReason``."""

from typing import TypeAlias

"""Why an SLO cannot be measured. A string, not an enum, so reasons can be added without a model change. Treat a value you do not recognize as NODATA with no specific reason. Current values: - `INITIALIZING`: the SLO, or its updated SLI, has not produced its first measurement yet. - `NO_SLI_DATA`: the SLI returned no data in the time window. - `SLI_ERROR`: the SLI query cannot be evaluated as written. Update the SLI. - `EVALUATION_FAILING`: CloudWatch could not evaluate the SLO. No customer action is needed."""
SloNoDataReason: TypeAlias = str
