"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardDatasetArn``."""

from typing import TypeAlias

"""The dataset the candidate was evaluated on: a SageMaker hub content DataSet ARN, optionally versioned, with a 12-digit or "aws" (public hub) account, or the S3 URI of an S3-backed dataset. These are the two forms the evaluation service records."""
LeaderboardDatasetArn: TypeAlias = str
