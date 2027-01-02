"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#EntityTypeSort``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import SerializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.ami_product_sort
    import capo_marketplace_catalog.types.container_product_sort
    import capo_marketplace_catalog.types.data_product_sort
    import capo_marketplace_catalog.types.express_private_offer_configuration_sort
    import capo_marketplace_catalog.types.machine_learning_product_sort
    import capo_marketplace_catalog.types.offer_set_sort
    import capo_marketplace_catalog.types.offer_sort
    import capo_marketplace_catalog.types.principal_offer_sort
    import capo_marketplace_catalog.types.resale_authorization_sort
    import capo_marketplace_catalog.types.saa_s_product_sort
    import capo_marketplace_catalog.types.subsidiary_authorization_sort


class EntityTypeSortDataProductSortMember(TypedDict, closed=True):
    DataProductSort: "capo_marketplace_catalog.types.data_product_sort.DataProductSort"


class EntityTypeSortSaaSProductSortMember(TypedDict, closed=True):
    SaaSProductSort: "capo_marketplace_catalog.types.saa_s_product_sort.SaaSProductSort"


class EntityTypeSortAmiProductSortMember(TypedDict, closed=True):
    AmiProductSort: "capo_marketplace_catalog.types.ami_product_sort.AmiProductSort"


class EntityTypeSortOfferSortMember(TypedDict, closed=True):
    OfferSort: "capo_marketplace_catalog.types.offer_sort.OfferSort"


class EntityTypeSortPrincipalOfferSortMember(TypedDict, closed=True):
    PrincipalOfferSort: (
        "capo_marketplace_catalog.types.principal_offer_sort.PrincipalOfferSort"
    )


class EntityTypeSortContainerProductSortMember(TypedDict, closed=True):
    ContainerProductSort: (
        "capo_marketplace_catalog.types.container_product_sort.ContainerProductSort"
    )


class EntityTypeSortResaleAuthorizationSortMember(TypedDict, closed=True):
    ResaleAuthorizationSort: "capo_marketplace_catalog.types.resale_authorization_sort.ResaleAuthorizationSort"


class EntityTypeSortMachineLearningProductSortMember(TypedDict, closed=True):
    MachineLearningProductSort: "capo_marketplace_catalog.types.machine_learning_product_sort.MachineLearningProductSort"


class EntityTypeSortOfferSetSortMember(TypedDict, closed=True):
    OfferSetSort: "capo_marketplace_catalog.types.offer_set_sort.OfferSetSort"


class EntityTypeSortExpressPrivateOfferConfigurationSortMember(TypedDict, closed=True):
    ExpressPrivateOfferConfigurationSort: "capo_marketplace_catalog.types.express_private_offer_configuration_sort.ExpressPrivateOfferConfigurationSort"


class EntityTypeSortSubsidiaryAuthorizationSortMember(TypedDict, closed=True):
    SubsidiaryAuthorizationSort: "capo_marketplace_catalog.types.subsidiary_authorization_sort.SubsidiaryAuthorizationSort"


EntityTypeSort: TypeAlias = (
    EntityTypeSortDataProductSortMember
    | EntityTypeSortSaaSProductSortMember
    | EntityTypeSortAmiProductSortMember
    | EntityTypeSortOfferSortMember
    | EntityTypeSortPrincipalOfferSortMember
    | EntityTypeSortContainerProductSortMember
    | EntityTypeSortResaleAuthorizationSortMember
    | EntityTypeSortMachineLearningProductSortMember
    | EntityTypeSortOfferSetSortMember
    | EntityTypeSortExpressPrivateOfferConfigurationSortMember
    | EntityTypeSortSubsidiaryAuthorizationSortMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EntityTypeSort) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EntityTypeSort: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DataProductSort" in value:
        import capo_marketplace_catalog.types.data_product_sort

        return {
            "DataProductSort": capo_marketplace_catalog.types.data_product_sort._serialize_json(
                value["DataProductSort"]
            )
        }
    elif "SaaSProductSort" in value:
        import capo_marketplace_catalog.types.saa_s_product_sort

        return {
            "SaaSProductSort": capo_marketplace_catalog.types.saa_s_product_sort._serialize_json(
                value["SaaSProductSort"]
            )
        }
    elif "AmiProductSort" in value:
        import capo_marketplace_catalog.types.ami_product_sort

        return {
            "AmiProductSort": capo_marketplace_catalog.types.ami_product_sort._serialize_json(
                value["AmiProductSort"]
            )
        }
    elif "OfferSort" in value:
        import capo_marketplace_catalog.types.offer_sort

        return {
            "OfferSort": capo_marketplace_catalog.types.offer_sort._serialize_json(
                value["OfferSort"]
            )
        }
    elif "PrincipalOfferSort" in value:
        import capo_marketplace_catalog.types.principal_offer_sort

        return {
            "PrincipalOfferSort": capo_marketplace_catalog.types.principal_offer_sort._serialize_json(
                value["PrincipalOfferSort"]
            )
        }
    elif "ContainerProductSort" in value:
        import capo_marketplace_catalog.types.container_product_sort

        return {
            "ContainerProductSort": capo_marketplace_catalog.types.container_product_sort._serialize_json(
                value["ContainerProductSort"]
            )
        }
    elif "ResaleAuthorizationSort" in value:
        import capo_marketplace_catalog.types.resale_authorization_sort

        return {
            "ResaleAuthorizationSort": capo_marketplace_catalog.types.resale_authorization_sort._serialize_json(
                value["ResaleAuthorizationSort"]
            )
        }
    elif "MachineLearningProductSort" in value:
        import capo_marketplace_catalog.types.machine_learning_product_sort

        return {
            "MachineLearningProductSort": capo_marketplace_catalog.types.machine_learning_product_sort._serialize_json(
                value["MachineLearningProductSort"]
            )
        }
    elif "OfferSetSort" in value:
        import capo_marketplace_catalog.types.offer_set_sort

        return {
            "OfferSetSort": capo_marketplace_catalog.types.offer_set_sort._serialize_json(
                value["OfferSetSort"]
            )
        }
    elif "ExpressPrivateOfferConfigurationSort" in value:
        import capo_marketplace_catalog.types.express_private_offer_configuration_sort

        return {
            "ExpressPrivateOfferConfigurationSort": capo_marketplace_catalog.types.express_private_offer_configuration_sort._serialize_json(
                value["ExpressPrivateOfferConfigurationSort"]
            )
        }
    elif "SubsidiaryAuthorizationSort" in value:
        import capo_marketplace_catalog.types.subsidiary_authorization_sort

        return {
            "SubsidiaryAuthorizationSort": capo_marketplace_catalog.types.subsidiary_authorization_sort._serialize_json(
                value["SubsidiaryAuthorizationSort"]
            )
        }
    else:
        raise SerializationError("EntityTypeSort: no variant present")
