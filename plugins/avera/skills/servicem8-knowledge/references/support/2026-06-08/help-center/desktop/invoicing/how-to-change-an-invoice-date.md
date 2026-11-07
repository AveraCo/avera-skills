> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How to change an invoice date

> Learn how to change an invoice date in ServiceM8.

Invoicing immediately on job completion is great for finalising job admin and getting paid. But sometimes, you just can’t send the invoice on site, or the same day (e.g. waiting on suppliers or subcontractors). If you have 7-day payment terms and it takes a week to finalise the invoice, it'll be overdue as soon as you send it, which can cause issues with your clients.

By default, an invoice's "date" is the day the job's status was updated to Completed, or the first date a PDF invoice was produced on the job (whichever occurred first). This is the date on which the invoice's due date is calculated, as well as the date various automations use (e.g. invoice follow-ups), and the date which syncs through to your accounting software.

## First, update your invoice templates

To be able to change the invoice date on jobs, **you must ensure all your invoice template/s contain one of the "invoice date" merge fields (introduced September 2022):**

* job.invoice\_date
* job.invoice\_date\_extended

On your invoices, these merge fields will autofill with the job's Completion date by default, however if you Change Invoice Date then generate the invoice, they will display your new date instead.

The 'Change Invoice Date' button will not appear if you do not have at least one invoice template containing an "invoice date" merge field (above). However, it's important to ensure all your invoice templates are up to date with one of the two invoice date merge fields, otherwise you might change the invoice date but use an old template, and the PDF won't display the updated date you've set.

Note, if you created your ServiceM8 account after September 2022, you likely won't need to update your templates, and can skip ahead to [How to Change Invoice Date.](#how-to-change-invoice-date)

## How to update your invoice templates

**OPTION 1 — Update your standard template:** ServiceM8's range of standard invoice templates have been updated with the new "invoice date" merge fields, so if you are using a standard template, you can go to Settings > Document Templates, and choose a new standard template by browsing then clicking 'Use this template'.

[<img src="https://mintcdn.com/servicem8/r_5WdzUEe3n8JQ9V/images/005-643-409-medium-41fe36d2-1d39-45fe-bb68-d2761cb85e42.png?fit=max&auto=format&n=r_5WdzUEe3n8JQ9V&q=85&s=6019b32c1f2649d2882fd33f58af1590" alt="" width="855" height="560" data-path="images/005-643-409-medium-41fe36d2-1d39-45fe-bb68-d2761cb85e42.png" />](/images/005-643-409-41fe36d2-1d39-45fe-bb68-d2761cb85e42.png)

**OPTION 2 — Edit your existing templates:** if you have custom invoice templates and Microsoft Word, you can download and update your invoice templates with one of the "invoice date" merge fields, then re-upload them back into ServiceM8. [Please see this help article on How to modify invoice or quote templates.](/help-center/advanced-setup/invoice-quote-templates/how-to-modify-invoice-or-quote-templates) Note that the merge field required is **job.invoice\_date** or **job.invoice\_date\_extended**

**OPTION 3 — Contact ServiceM8 Support:** if you have custom templates but you're not familiar with merge fields, please contact our team at **[support@servicem8.com](mailto:support@servicem8.com)** and we can help make this minor change to your invoice templates. Please include your templates as attachments to your email request — see the first part of [this help article](/help-center/advanced-setup/invoice-quote-templates/how-to-modify-invoice-or-quote-templates) on how to download an invoice template, then later in the article for how to re-upload once they're ready.

**OPTION 4 — Contact your ServiceM8 Partner**

## How to Change Invoice Date (in the Legacy Job Card)

An invoice's date can only be changed via its job card, in the Online Dashboard. To do so, click the drop-down to the side of the 'Produce Invoice' button, then 'Change Invoice Date'.

<img src="https://mintcdn.com/servicem8/r_5WdzUEe3n8JQ9V/images/005-643-411-e92b055b-5229-44a5-8149-af759f685833.png?fit=max&auto=format&n=r_5WdzUEe3n8JQ9V&q=85&s=be0d46e101b809a5a4f0228391bc6e08" alt="" width="761" height="525" data-path="images/005-643-411-e92b055b-5229-44a5-8149-af759f685833.png" />

Set a new invoice date, then Save.

<img src="https://mintcdn.com/servicem8/r_5WdzUEe3n8JQ9V/images/005-643-413-96c9bc7a-2898-4740-bae6-4b58e430aedc.png?fit=max&auto=format&n=r_5WdzUEe3n8JQ9V&q=85&s=08848414d9fd9e4101ef8ee27271a4a1" alt="" width="367" height="342" data-path="images/005-643-413-96c9bc7a-2898-4740-bae6-4b58e430aedc.png" />

When ready, Produce Invoice. Provided your invoice template is updated with a "invoice date" merge field (see above), the date displayed on your invoice PDF will reflect your new date. Your accounting package, live statements and related automations will all use the new invoice date.

<img src="https://mintcdn.com/servicem8/r_5WdzUEe3n8JQ9V/images/005-643-415-e9338ea8-6a86-4766-baf1-3ab20f996a13.png?fit=max&auto=format&n=r_5WdzUEe3n8JQ9V&q=85&s=a9aef0d1476ba14285580f2d4c7b48d7" alt="" width="705" height="316" data-path="images/005-643-415-e9338ea8-6a86-4766-baf1-3ab20f996a13.png" />

## How to Change Invoice Date (in the Enhanced Job Card)

An invoice's date can only be changed via its job card, in the Online Dashboard. To do so in the Enhanced Job Card, go to the Billing tab, and in the top-right corner, click the drop-down arrow, then “Customise Invoice” and you’ll find an option here to change the invoice date:

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-123-611-medium-Screenshot%202025-02-18%20at%202.12.35%20pm.png" alt="" />](/images/009-123-611-Screenshot%202025-02-18%20at%202.12.35%20pm.png)

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-123-613-medium-Screenshot%202025-02-18%20at%202.12.45%20pm.png" alt="" />](/images/009-123-613-Screenshot%202025-02-18%20at%202.12.45%20pm.png)

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-123-615-medium-Screenshot%202025-02-18%20at%202.12.55%20pm.png" alt="" />](/images/009-123-615-Screenshot%202025-02-18%20at%202.12.55%20pm.png)

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-123-617-medium-Screenshot%202025-02-18%20at%202.13.59%20pm.png" alt="" />](/images/009-123-617-Screenshot%202025-02-18%20at%202.13.59%20pm.png)

## Related FAQs

* [How is the invoice date set in ServiceM8?](/questions/invoices/servicem8-tip-invoice-date-set)
