"""Generated from Smithy shape ``com.amazonaws.wellarchitected#OrganizationalReportFormat``."""

from typing import Literal, TypeAlias

"""<p>The output format for an Organizational Report artifact retrieved through GetAgentOrganizationalReportData or delivered through SendAgentOrganizationalReportDataToS3.</p>"""
OrganizationalReportFormat: TypeAlias = Literal[
    "CSV",
    "JSON",
    "PARQUET",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationalReportFormat) -> str:
    return value
