"""Generated from Smithy shape ``com.amazonaws.invoicing#ProcurementPortalPreference``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_invoicing.types.account_id_string
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.basic_string_without_space
    import capo_invoicing.types.buyer_domain
    import capo_invoicing.types.contacts
    import capo_invoicing.types.einvoice_delivery_preference
    import capo_invoicing.types.email_string
    import capo_invoicing.types.marketplace_punch_out_preference
    import capo_invoicing.types.procurement_portal_name
    import capo_invoicing.types.procurement_portal_preference_arn_string
    import capo_invoicing.types.procurement_portal_preference_selector
    import capo_invoicing.types.procurement_portal_preference_status
    import capo_invoicing.types.supplier_domain
    import capo_invoicing.types.test_env_preference


class ProcurementPortalPreference(TypedDict, closed=True):
    aws_account_id: "capo_invoicing.types.account_id_string.AccountIdString"
    """<p>The Amazon Web Services account ID associated with this procurement portal preference.</p>"""
    procurement_portal_preference_arn: "capo_invoicing.types.procurement_portal_preference_arn_string.ProcurementPortalPreferenceArnString"
    """<p>The Amazon Resource Name (ARN) of the procurement portal preference.</p>"""
    procurement_portal_name: (
        "capo_invoicing.types.procurement_portal_name.ProcurementPortalName"
    )
    """<p>The name of the procurement portal.</p>"""
    buyer_domain: "capo_invoicing.types.buyer_domain.BuyerDomain"
    """<p>The domain identifier for the buyer in the procurement portal.</p>"""
    buyer_identifier: (
        "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
    )
    """<p>The unique identifier for the buyer in the procurement portal.</p>"""
    einvoice_delivery_email: NotRequired[
        "capo_invoicing.types.email_string.EmailString"
    ]
    """<p>The production email address that receives customer invoices for Zip.</p>"""
    supplier_domain: "capo_invoicing.types.supplier_domain.SupplierDomain"
    """<p>The domain identifier for the supplier in the procurement portal.</p>"""
    supplier_identifier: (
        "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
    )
    """<p>The supplier identifier in the procurement portal.</p>"""
    selector: NotRequired[
        "capo_invoicing.types.procurement_portal_preference_selector.ProcurementPortalPreferenceSelector"
    ]
    procurement_portal_shared_secret: NotRequired[
        "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
    ]
    """<p>The shared secret or authentication credential used for secure communication with the procurement portal.</p>"""
    procurement_portal_instance_endpoint: NotRequired[
        "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
    ]
    """<p>The endpoint URL where e-invoices are delivered to the procurement portal.</p>"""
    purchase_order_retrieval_endpoint: NotRequired[
        "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
    ]
    """<p>The endpoint URL used for retrieving purchase orders from the procurement portal.</p>"""
    test_env_preference: NotRequired[
        "capo_invoicing.types.test_env_preference.TestEnvPreference"
    ]
    """<p>Configuration on settings for the test environment of the procurement portal.</p>"""
    einvoice_delivery_enabled: "bool"
    """<p>Indicates whether e-invoice delivery is enabled for this procurement portal preference.</p>"""
    einvoice_delivery_preference: NotRequired[
        "capo_invoicing.types.einvoice_delivery_preference.EinvoiceDeliveryPreference"
    ]
    """<p>The e-invoice delivery configuration including document types, attachment types, and customization settings.</p>"""
    purchase_order_retrieval_enabled: "bool"
    """<p>Indicates whether purchase order retrieval is enabled for this procurement portal preference.</p>"""
    marketplace_punch_out_enabled: NotRequired["bool"]
    """<p>Indicates whether Amazon Web Services Marketplace PunchOut is enabled for this procurement portal preference. Defaults to <code>false</code>.</p>"""
    marketplace_punch_out_preference: NotRequired[
        "capo_invoicing.types.marketplace_punch_out_preference.MarketplacePunchOutPreference"
    ]
    """<p>The Amazon Web Services Marketplace PunchOut configuration for this procurement portal preference. This is present when <code>MarketplacePunchOutEnabled</code> is <code>true</code>.</p>"""
    contacts: NotRequired["capo_invoicing.types.contacts.Contacts"]
    """<p>List of contact information for portal administrators and technical contacts. This list is empty for a <code>CUSTOM</code> preference.</p>"""
    einvoice_delivery_preference_status: NotRequired[
        "capo_invoicing.types.procurement_portal_preference_status.ProcurementPortalPreferenceStatus"
    ]
    """<p>The current status of the e-invoice delivery preference.</p>"""
    einvoice_delivery_preference_status_reason: NotRequired[
        "capo_invoicing.types.basic_string.BasicString"
    ]
    """<p>The reason for the current e-invoice delivery preference status.</p>"""
    purchase_order_retrieval_preference_status: NotRequired[
        "capo_invoicing.types.procurement_portal_preference_status.ProcurementPortalPreferenceStatus"
    ]
    """<p>The current status of the purchase order retrieval preference.</p>"""
    purchase_order_retrieval_preference_status_reason: NotRequired[
        "capo_invoicing.types.basic_string.BasicString"
    ]
    """<p>The reason for the current purchase order retrieval preference status.</p>"""
    version: "int"
    """<p>The version number of the procurement portal preference configuration.</p>"""
    create_date: "datetime.datetime"
    """<p>The date and time when the procurement portal preference was created.</p>"""
    last_update_date: "datetime.datetime"
    """<p>The date and time when the procurement portal preference was last updated.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ProcurementPortalPreference) -> dict:
    out: dict = {}
    out["AwsAccountId"] = value["aws_account_id"]
    out["ProcurementPortalPreferenceArn"] = value["procurement_portal_preference_arn"]
    import capo_invoicing.types.procurement_portal_name

    out["ProcurementPortalName"] = (
        capo_invoicing.types.procurement_portal_name.serialize_aws_json_1_0(
            value["procurement_portal_name"]
        )
    )
    import capo_invoicing.types.buyer_domain

    out["BuyerDomain"] = capo_invoicing.types.buyer_domain.serialize_aws_json_1_0(
        value["buyer_domain"]
    )
    out["BuyerIdentifier"] = value["buyer_identifier"]
    if "einvoice_delivery_email" in value:
        out["EinvoiceDeliveryEmail"] = value["einvoice_delivery_email"]
    import capo_invoicing.types.supplier_domain

    out["SupplierDomain"] = capo_invoicing.types.supplier_domain.serialize_aws_json_1_0(
        value["supplier_domain"]
    )
    out["SupplierIdentifier"] = value["supplier_identifier"]
    if "selector" in value:
        import capo_invoicing.types.procurement_portal_preference_selector

        out["Selector"] = (
            capo_invoicing.types.procurement_portal_preference_selector.serialize_aws_json_1_0(
                value["selector"]
            )
        )
    if "procurement_portal_shared_secret" in value:
        out["ProcurementPortalSharedSecret"] = value["procurement_portal_shared_secret"]
    if "procurement_portal_instance_endpoint" in value:
        out["ProcurementPortalInstanceEndpoint"] = value[
            "procurement_portal_instance_endpoint"
        ]
    if "purchase_order_retrieval_endpoint" in value:
        out["PurchaseOrderRetrievalEndpoint"] = value[
            "purchase_order_retrieval_endpoint"
        ]
    if "test_env_preference" in value:
        import capo_invoicing.types.test_env_preference

        out["TestEnvPreference"] = (
            capo_invoicing.types.test_env_preference.serialize_aws_json_1_0(
                value["test_env_preference"]
            )
        )
    out["EinvoiceDeliveryEnabled"] = value["einvoice_delivery_enabled"]
    if "einvoice_delivery_preference" in value:
        import capo_invoicing.types.einvoice_delivery_preference

        out["EinvoiceDeliveryPreference"] = (
            capo_invoicing.types.einvoice_delivery_preference.serialize_aws_json_1_0(
                value["einvoice_delivery_preference"]
            )
        )
    out["PurchaseOrderRetrievalEnabled"] = value["purchase_order_retrieval_enabled"]
    if "marketplace_punch_out_enabled" in value:
        out["MarketplacePunchOutEnabled"] = value["marketplace_punch_out_enabled"]
    if "marketplace_punch_out_preference" in value:
        import capo_invoicing.types.marketplace_punch_out_preference

        out["MarketplacePunchOutPreference"] = (
            capo_invoicing.types.marketplace_punch_out_preference.serialize_aws_json_1_0(
                value["marketplace_punch_out_preference"]
            )
        )
    if "contacts" in value:
        import capo_invoicing.types.contacts

        out["Contacts"] = capo_invoicing.types.contacts.serialize_aws_json_1_0(
            value["contacts"]
        )
    if "einvoice_delivery_preference_status" in value:
        import capo_invoicing.types.procurement_portal_preference_status

        out["EinvoiceDeliveryPreferenceStatus"] = (
            capo_invoicing.types.procurement_portal_preference_status.serialize_aws_json_1_0(
                value["einvoice_delivery_preference_status"]
            )
        )
    if "einvoice_delivery_preference_status_reason" in value:
        out["EinvoiceDeliveryPreferenceStatusReason"] = value[
            "einvoice_delivery_preference_status_reason"
        ]
    if "purchase_order_retrieval_preference_status" in value:
        import capo_invoicing.types.procurement_portal_preference_status

        out["PurchaseOrderRetrievalPreferenceStatus"] = (
            capo_invoicing.types.procurement_portal_preference_status.serialize_aws_json_1_0(
                value["purchase_order_retrieval_preference_status"]
            )
        )
    if "purchase_order_retrieval_preference_status_reason" in value:
        out["PurchaseOrderRetrievalPreferenceStatusReason"] = value[
            "purchase_order_retrieval_preference_status_reason"
        ]
    out["Version"] = value["version"]
    import capo_invoicing.types._prelude.timestamp

    out["CreateDate"] = capo_invoicing.types._prelude.timestamp.serialize_aws_json_1_0(
        value["create_date"]
    )
    import capo_invoicing.types._prelude.timestamp

    out["LastUpdateDate"] = (
        capo_invoicing.types._prelude.timestamp.serialize_aws_json_1_0(
            value["last_update_date"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ProcurementPortalPreference:
    out: ProcurementPortalPreference = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("ProcurementPortalPreferenceArn") is not None:
        out["procurement_portal_preference_arn"] = data[
            "ProcurementPortalPreferenceArn"
        ]
    else:
        out["procurement_portal_preference_arn"] = ""
    if data.get("ProcurementPortalName") is not None:
        import capo_invoicing.types.procurement_portal_name

        out["procurement_portal_name"] = (
            capo_invoicing.types.procurement_portal_name.deserialize_aws_json_1_0(
                data["ProcurementPortalName"]
            )
        )
    else:
        import typing

        out["procurement_portal_name"] = typing.cast(
            "capo_invoicing.types.procurement_portal_name.ProcurementPortalName", ""
        )
    if data.get("BuyerDomain") is not None:
        import capo_invoicing.types.buyer_domain

        out["buyer_domain"] = (
            capo_invoicing.types.buyer_domain.deserialize_aws_json_1_0(
                data["BuyerDomain"]
            )
        )
    else:
        import typing

        out["buyer_domain"] = typing.cast(
            "capo_invoicing.types.buyer_domain.BuyerDomain", ""
        )
    if data.get("BuyerIdentifier") is not None:
        out["buyer_identifier"] = data["BuyerIdentifier"]
    else:
        out["buyer_identifier"] = ""
    if data.get("EinvoiceDeliveryEmail") is not None:
        out["einvoice_delivery_email"] = data["EinvoiceDeliveryEmail"]
    if data.get("SupplierDomain") is not None:
        import capo_invoicing.types.supplier_domain

        out["supplier_domain"] = (
            capo_invoicing.types.supplier_domain.deserialize_aws_json_1_0(
                data["SupplierDomain"]
            )
        )
    else:
        import typing

        out["supplier_domain"] = typing.cast(
            "capo_invoicing.types.supplier_domain.SupplierDomain", ""
        )
    if data.get("SupplierIdentifier") is not None:
        out["supplier_identifier"] = data["SupplierIdentifier"]
    else:
        out["supplier_identifier"] = ""
    if data.get("Selector") is not None:
        import capo_invoicing.types.procurement_portal_preference_selector

        out["selector"] = (
            capo_invoicing.types.procurement_portal_preference_selector.deserialize_aws_json_1_0(
                data["Selector"]
            )
        )
    if data.get("ProcurementPortalSharedSecret") is not None:
        out["procurement_portal_shared_secret"] = data["ProcurementPortalSharedSecret"]
    if data.get("ProcurementPortalInstanceEndpoint") is not None:
        out["procurement_portal_instance_endpoint"] = data[
            "ProcurementPortalInstanceEndpoint"
        ]
    if data.get("PurchaseOrderRetrievalEndpoint") is not None:
        out["purchase_order_retrieval_endpoint"] = data[
            "PurchaseOrderRetrievalEndpoint"
        ]
    if data.get("TestEnvPreference") is not None:
        import capo_invoicing.types.test_env_preference

        out["test_env_preference"] = (
            capo_invoicing.types.test_env_preference.deserialize_aws_json_1_0(
                data["TestEnvPreference"]
            )
        )
    if data.get("EinvoiceDeliveryEnabled") is not None:
        out["einvoice_delivery_enabled"] = data["EinvoiceDeliveryEnabled"]
    else:
        out["einvoice_delivery_enabled"] = False
    if data.get("EinvoiceDeliveryPreference") is not None:
        import capo_invoicing.types.einvoice_delivery_preference

        out["einvoice_delivery_preference"] = (
            capo_invoicing.types.einvoice_delivery_preference.deserialize_aws_json_1_0(
                data["EinvoiceDeliveryPreference"]
            )
        )
    if data.get("PurchaseOrderRetrievalEnabled") is not None:
        out["purchase_order_retrieval_enabled"] = data["PurchaseOrderRetrievalEnabled"]
    else:
        out["purchase_order_retrieval_enabled"] = False
    if data.get("MarketplacePunchOutEnabled") is not None:
        out["marketplace_punch_out_enabled"] = data["MarketplacePunchOutEnabled"]
    if data.get("MarketplacePunchOutPreference") is not None:
        import capo_invoicing.types.marketplace_punch_out_preference

        out["marketplace_punch_out_preference"] = (
            capo_invoicing.types.marketplace_punch_out_preference.deserialize_aws_json_1_0(
                data["MarketplacePunchOutPreference"]
            )
        )
    if data.get("Contacts") is not None:
        import capo_invoicing.types.contacts

        out["contacts"] = capo_invoicing.types.contacts.deserialize_aws_json_1_0(
            data["Contacts"]
        )
    if data.get("EinvoiceDeliveryPreferenceStatus") is not None:
        import capo_invoicing.types.procurement_portal_preference_status

        out["einvoice_delivery_preference_status"] = (
            capo_invoicing.types.procurement_portal_preference_status.deserialize_aws_json_1_0(
                data["EinvoiceDeliveryPreferenceStatus"]
            )
        )
    if data.get("EinvoiceDeliveryPreferenceStatusReason") is not None:
        out["einvoice_delivery_preference_status_reason"] = data[
            "EinvoiceDeliveryPreferenceStatusReason"
        ]
    if data.get("PurchaseOrderRetrievalPreferenceStatus") is not None:
        import capo_invoicing.types.procurement_portal_preference_status

        out["purchase_order_retrieval_preference_status"] = (
            capo_invoicing.types.procurement_portal_preference_status.deserialize_aws_json_1_0(
                data["PurchaseOrderRetrievalPreferenceStatus"]
            )
        )
    if data.get("PurchaseOrderRetrievalPreferenceStatusReason") is not None:
        out["purchase_order_retrieval_preference_status_reason"] = data[
            "PurchaseOrderRetrievalPreferenceStatusReason"
        ]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = 0
    if data.get("CreateDate") is not None:
        import capo_invoicing.types._prelude.timestamp

        out["create_date"] = (
            capo_invoicing.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["CreateDate"]
            )
        )
    else:
        import datetime

        out["create_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastUpdateDate") is not None:
        import capo_invoicing.types._prelude.timestamp

        out["last_update_date"] = (
            capo_invoicing.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["LastUpdateDate"]
            )
        )
    else:
        import datetime

        out["last_update_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: ProcurementPortalPreference) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "einvoice_delivery_email" in value:
        out["einvoice_delivery_email"] = "*** Sensitive Data Redacted ***"
    if "test_env_preference" in value:
        import capo_invoicing.types.test_env_preference

        out["test_env_preference"] = (
            capo_invoicing.types.test_env_preference.redact_sensitive(
                value["test_env_preference"]
            )
        )
    if "contacts" in value:
        import capo_invoicing.types.contacts

        out["contacts"] = capo_invoicing.types.contacts.redact_sensitive(
            value["contacts"]
        )
    return out
