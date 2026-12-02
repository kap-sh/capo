"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramIdentifier``."""

from typing import TypeAlias

"""<p>A trusted access program ID or its system-owned global ARN, arn:&lt;partition&gt;:bedrock::aws:trusted-access-program/&lt;id&gt;. The program ID must contain 3 to 64 characters. An ARN must use this request's AWS partition.</p>"""
TrustedAccessProgramIdentifier: TypeAlias = str
