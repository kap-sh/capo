$version: "2.0"

namespace com.amazonaws.invoicing

use capo#positional

apply BatchGetInvoiceProfile @positional(["AccountIds"])
apply CreateInvoiceUnit @positional(["Name"])
apply DeleteInvoiceUnit @positional(["InvoiceUnitArn"])
apply DeleteProcurementPortalPreference @positional(["ProcurementPortalPreferenceArn"])
apply GetEinvoiceDocument @positional(["EinvoiceId"])
apply GetInvoicePDF @positional(["InvoiceId"])
apply GetInvoiceUnit @positional(["InvoiceUnitArn"])
apply GetProcurementPortalPreference @positional(["ProcurementPortalPreferenceArn"])
apply ListProcurementPortalSuppliers @positional(["PortalIdentifier"])
apply ListTagsForResource @positional(["ResourceArn"])
apply PutProcurementPortalPreference @positional(["ProcurementPortalPreferenceArn"])
apply SendProcurementPortalValidation @positional(["ProcurementPortalPreferenceArn"])
apply TagResource @positional(["ResourceArn"])
apply UntagResource @positional(["ResourceArn"])
apply UpdateInvoiceUnit @positional(["InvoiceUnitArn"])
apply UpdateProcurementPortalPreferenceStatus @positional(["ProcurementPortalPreferenceArn"])
apply VerifyProcurementPortalValidation @positional(["ProcurementPortalPreferenceArn"])
