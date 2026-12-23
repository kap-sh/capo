"""Generated from Smithy shape ``com.amazonaws.continuum#FindingFilePath``."""

from typing import TypeAlias

"""The existing code path exactly as reported by the producer. Adding repository labels does not rewrite, normalize, or change this field's bytes or format. Existing scanner paths can already include a workspace root followed by the repository workspace directory; single-repository Builds can omit that directory. Customer-submitted code locations likewise retain their submitted path. Use the additive sourceRepository to identify the repository, not path prefixes. An absent sourceRepository means unknown lineage; it does not change filePath."""
FindingFilePath: TypeAlias = str
