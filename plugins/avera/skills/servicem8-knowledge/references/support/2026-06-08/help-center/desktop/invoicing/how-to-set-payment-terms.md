> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How to set Payment Terms

> Learn how to set Payment Terms in ServiceM8.

There are two areas of ServiceM8 where you can set invoice payment terms for clients (i.e. the number of days they have to pay their invoice, which is used to calculate and insert payment due dates in invoice templates, or when automated invoice payment requests are sent to clients using the Automation Add-on etc):

* The default payment terms to be applied to all regular jobs/clients; and
* Client-specific payment terms, where it's necessary to apply different payment terms.

## Default Payment Terms for all Jobs/Clients

You can set standard Invoice Payment Terms to be used for all customers in **Settings > Preferences > Invoicing > Invoicing Terms**:

<img src="https://mintcdn.com/servicem8/PvKuDmDLzNVHKzuM/images/002-803-987-Screen_Shot_2019-09-18_at_5.12.18_pm.png?fit=max&auto=format&n=PvKuDmDLzNVHKzuM&q=85&s=21248ef72214bd704f275d738ec6a3f2" alt="" width="804" height="195" data-path="images/002-803-987-Screen_Shot_2019-09-18_at_5.12.18_pm.png" />

The Invoicing Terms "Invoice period" that you select here will be applied to invoices for all customers, except where you have set specific customers to a non-standard Payment Term.

## Client-specific Payment Terms

[<img src="https://mintcdn.com/servicem8/d9pWgThfAoP_djbj/images/002-590-913-medium-1698aeed-ca65-400f-9ba5-ef0850138a13.png?fit=max&auto=format&n=d9pWgThfAoP_djbj&q=85&s=6fa7c5bdd1d69e89c3245933fb614272" alt="" width="855" height="556" data-path="images/002-590-913-medium-1698aeed-ca65-400f-9ba5-ef0850138a13.png" />](/images/002-590-913-1698aeed-ca65-400f-9ba5-ef0850138a13.png)

To set payment terms to a client which are different to your default terms, go to **Clients > Open Client (for the relevant client) > Billing Details > Payment Terms**.

"Prepaid" and "COD" (i.e. cash on delivery) options are equivalent to 0 days.

**Tip:** Any clients without a specific Payment Terms option selected will use your account’s default Payment Terms configured in **Settings** > **Preferences** > **Invoicing > Invoicing Terms.**

Before 2019, the ability to set non-default payment terms for a client was only possible by activating the Customer Payment Terms Add-on. This add-on has been deprecated and the ability to set non-default payment terms for a client is now available in all accounts.

## When you produce an invoice for a client, the invoice's Due Date is set according to the client's Payment Terms

[<img src="https://mintcdn.com/servicem8/d9pWgThfAoP_djbj/images/002-590-915-medium-2516e53e-6685-4ee9-89e1-0d4cdf209b5d.png?fit=max&auto=format&n=d9pWgThfAoP_djbj&q=85&s=85f6b5ad06e74fb25e5657616e57536b" alt="When you produce an invoice for a client, the invoice's Due Date is set according to the client's Payment Terms" width="855" height="448" data-path="images/002-590-915-medium-2516e53e-6685-4ee9-89e1-0d4cdf209b5d.png" />](/images/002-590-915-2516e53e-6685-4ee9-89e1-0d4cdf209b5d.png)

The payment due date is calculated from the date the job was Completed, or the date the first PDF invoice was produced on the job (whichever came first).

## You can also display the Payment Terms instead of the Due Date on your invoices

If you would prefer to display the terms rather than the due date (e.g. show "Payment Terms: Prepaid" instead of "Due Date: 12/09/2026"), you can customise your invoice template to accomplish this. You'll need to insert a merge field into your MS Word docx template with the field code **\{company.customfield\_payment\_terms}**.

See [this help article](/help-center/advanced-setup/invoice-quote-templates/how-to-modify-invoice-or-quote-templates) for information on how to customise your templates.

## How Customer Payment Terms syncs with accounting packages

* Due Dates calculated for each invoice using client-specific payment terms **will** sync to your accounting package. The Due Date for each invoice will match in both ServiceM8 and your connected accounting package.
* If you select client-specific Payment Terms in your accounting package, these **will not** sync to ServiceM8.
* Non-default Payment Terms applied to clients in ServiceM8 **will not** sync to the client database of your connected accounting package.

## Related FAQs

* [Can we include a specific date in our PDF quotes for when the quote is valid til?](/questions/quotes/include-specific-date-pdf-quotes-quote-valid-til)
