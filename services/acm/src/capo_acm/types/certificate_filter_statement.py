"""Generated from Smithy shape ``com.amazonaws.acm#CertificateFilterStatement``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.certificate_filter
    import capo_acm.types.certificate_filter_statement
    import capo_acm.types.certificate_filter_statement_list


class CertificateFilterStatementAndMember(TypedDict, closed=True):
    And: "capo_acm.types.certificate_filter_statement_list.CertificateFilterStatementList"


class CertificateFilterStatementOrMember(TypedDict, closed=True):
    Or: "capo_acm.types.certificate_filter_statement_list.CertificateFilterStatementList"


class CertificateFilterStatementNotMember(TypedDict, closed=True):
    Not: "capo_acm.types.certificate_filter_statement.CertificateFilterStatement"


class CertificateFilterStatementFilterMember(TypedDict, closed=True):
    Filter: "capo_acm.types.certificate_filter.CertificateFilter"


CertificateFilterStatement: TypeAlias = (
    CertificateFilterStatementAndMember
    | CertificateFilterStatementOrMember
    | CertificateFilterStatementNotMember
    | CertificateFilterStatementFilterMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateFilterStatement) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CertificateFilterStatement: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "And" in value:
        import capo_acm.types.certificate_filter_statement_list

        return {
            "And": capo_acm.types.certificate_filter_statement_list._serialize_aws_json_1_1(
                value["And"]
            )
        }
    elif "Or" in value:
        import capo_acm.types.certificate_filter_statement_list

        return {
            "Or": capo_acm.types.certificate_filter_statement_list._serialize_aws_json_1_1(
                value["Or"]
            )
        }
    elif "Not" in value:
        import capo_acm.types.certificate_filter_statement

        return {
            "Not": capo_acm.types.certificate_filter_statement._serialize_aws_json_1_1(
                value["Not"]
            )
        }
    elif "Filter" in value:
        import capo_acm.types.certificate_filter

        return {
            "Filter": capo_acm.types.certificate_filter._serialize_aws_json_1_1(
                value["Filter"]
            )
        }
    else:
        raise SerializationError("CertificateFilterStatement: no variant present")
