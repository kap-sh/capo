"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunId``."""

from typing import TypeAlias

"""The ID of a run, unique within its experiment. For a reported run, the caller chooses the ID on the first PutExperimentRunResults call, for example a CI build ID. It cannot start with "run-", which is reserved for service-generated IDs. For a hosted run, the service generates the ID: "run-" followed by 26 characters. The run's log stream is named {experimentId}/{runId}. An ID is never reused. PutExperimentRunResults fails with a ConflictException (RUN_TERMINAL) for a run that has ended, and (RUN_ID_DELETED) for the ID of a deleted run."""
ExperimentRunId: TypeAlias = str
