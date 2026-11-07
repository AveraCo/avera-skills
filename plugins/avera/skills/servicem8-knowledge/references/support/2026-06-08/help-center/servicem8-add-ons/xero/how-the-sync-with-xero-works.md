> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How the sync with Xero works

> Learn about how the sync with Xero works in ServiceM8.

<iframe src="https://fast.wistia.net/embed/iframe/ia3gna5013?web_component=true&seo=false" width="100%" height="400" frameBorder="0" allowFullScreen />

## Invoices

* Invoices are sent to Xero when Approved from the Invoicing page (in the Online Dashboard, or the iOS app).
* Once Approved to Xero, if you make changes to the invoice in ServiceM8 which affect the total amount, then the invoice's line items will re-sync and update to Xero.
* Invoices created in Xero are not sent to ServiceM8.

**Note:** Invoices with a value of zero will not be sent to Xero when approved.

## Payments

Payments received against an invoice in ServiceM8 will be applied to the account of your choice in Xero. You can change this account in Settings > Preferences > Invoicing.

Payments will have the reference set based on payment type, e.g. VISA, EFTPOS, PayPal, etc.

* Payments received against an invoice in ServiceM8 before approval will be sent to Xero when the invoice is exported
* Payments received against an invoice in ServiceM8 after approval will be sent to Xero immediately
* Payments received in Xero against an invoice which was exported from ServiceM8 will be synced to ServiceM8 within 30 minutes
* Once full payment has been received in Xero, the invoice will be marked as paid in ServiceM8

## Contacts and Items

**Contacts and items entered into Xero:**  Contacts and items entered or imported into Xero will be synced to ServiceM8 within 30 minutes. Items in Xero will be imported into ServiceM8 as Materials. After the initial import from Xero to ServiceM8, changes made to these Clients and Items in either program will update the other within 30 minutes.

**Clients and materials entered into ServiceM8:**  Clients and materials entered or imported into ServiceM8 will only be sent to Xero with an 'approved' invoice. Once the client and/or material is sent to Xero with an invoice they it will remain synced, with changes made in either program updating the other within 30 minutes.

Contacts **deleted or archived** in Xero will be removed from ServiceM8 within 30 minutes. 

Contacts are archived in Xero when deleted from ServiceM8 while Items are deleted when removed from ServiceM8.

Items deleted or set to inactive in Xero will not be deleted in ServiceM8.

**Note:** A client in ServiceM8 not yet synced with Xero will be overwritten if the same client is entered manually into Xero.

**Are all contacts in Xero imported?** No, suppliers will not be imported. A supplier in Xero is a contact that has had a bill applied to them. If a contact is both a customer and a supplier, it will be imported.

## Tax Settings

On integration, all taxes in Xero will be imported into ServiceM8. All changes made to tax settings in Xero will sync to ServiceM8, any changes to taxes made in ServiceM8 will **not** sync back to Xero.

\----------

If you'd like to try Xero with ServiceM8, you can try Xero free [here](https://www.xero.com/signup/?xtid=x30servicem8).

## Related FAQs

* [Are Chart of Accounts synced from Xero?](/questions/integrations/chart-accounts-synced-xero)
* [Are Clients synced with Xero (please specify whether 1-way or 2-way sync)?](/questions/integrations/clients-synced-xero-please-specify-whether-1-way-2-way-sync)
* [Are Sales Invoices synced with Xero?](/questions/invoices/sales-invoices-synced-xero)
* [Are Tax Rates and Account Codes synced from Xero?](/questions/integrations/tax-rates-account-codes-synced-xero)
* [How do I link my invoices to Xero?](/questions/invoices/link-invoices-xero)
* [Will ServiceM8 create a contact in Xero if the contact does not already exist?](/questions/invoices/invoices-sent-servicem8-xero-create-contact-contact-not-alread)
