> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How to send invoices for card payment online

> Learn how to send invoices for card payment online in ServiceM8.

<iframe src="https://fast.wistia.net/embed/iframe/fe55ucxh2h?web_component=true&seo=false" width="100%" height="400" frameBorder="0" allowFullScreen />

In addition to being able to [take mobile payments on site with the ServiceM8 app](/help-center/servicem8-add-ons/stripe/how-to-take-card-payments-on-site), you can also email and/or SMS invoices to your clients with the option for them to pay by card, online. This is great for when the client isn't present on job completion, or you're not in a position to finalise the invoice on site.

To give clients the ability to pay their invoices online, you'll need to activate the ServiceM8 Pay add-on. If you haven’t done so already, see [How to get started with ServiceM8 Pay.](/help-center/servicem8-add-ons/servicem8-pay/how-to-get-started-with-servicem8-pay)

## First, check your templates

Once you've activated ServiceM8 Pay, review your invoice template/s, and the Email & SMS templates you use when you send your invoices to clients through ServiceM8.

Look for the **\{document}** merge field code:

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/008-334-512-medium-Screenshot%202024-05-16%20at%2011.23.27%20am.png" alt="Document merge field in invoice template" />](/images/008-334-512-Screenshot%202024-05-16%20at%2011.23.27%20am.png)

When you generate a PDF invoice, then email and SMS it to a client, the \{document} field code automatically converts into a unique link for the client to view their invoice online:

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/008-334-514-medium-Screenshot%202024-05-16%20at%2011.13.07%20am.png" alt="Online invoice link generated from merge field" />](/images/008-334-514-Screenshot%202024-05-16%20at%2011.13.07%20am.png)

**NOTE**

* The \{document} field code is included by default in many of the standard email, SMS and invoice templates pre-populated in new ServiceM8 accounts, so you may not need to do anything.
* You must generate the invoice PDF, then email it to the client, before it will be accessible to view online.
* When ServiceM8 is connected to ServiceM8 Pay & Stripe, the online invoice portal accessible via the special \{document} link will always include the button to 'Pay Now' by card i.e. where the ServiceM8 Pay or Stripe Payments add-on is activated in an account, all online invoices will present the option to pay by card. This cannot be switched on and off, on a "per-job" basis.
* If you don't want clients to be able to pay online, remove the \{document} field from the relevant email template/s (Account > Settings > Email Templates), SMS Templates (Account > Settings > SMS Templates) and your invoice template/s (Account > Settings > Document Templates) [See here for guidance on editing invoice templates](/help-center/advanced-setup/invoice-quote-templates/how-to-modify-invoice-or-quote-templates).

### How to send invoices for online payment, from the app

To send clients their invoice to pay online, Check Out of the job, finalise the billable items in the Billing page, the tap 'Finish' in the top-right, to generate the PDF invoice:

[<img src="https://mintcdn.com/servicem8/U9ltwSwi6ewhqEzR/images/008-334-595-medium-Checkout-process.png?fit=max&auto=format&n=U9ltwSwi6ewhqEzR&q=85&s=c3da0105e63ea4c53f74a7ef6301351f" alt="Job checkout and billing process in app" width="855" height="570" data-path="images/008-334-595-medium-Checkout-process.png" />](/images/008-334-595-Checkout-process.png)

Review the PDF invoice, then tap the email icon to draft your email to the client, keeping in mind the \{document} field code will automatically convert to a unique online invoice link after sending:

[<img src="https://mintcdn.com/servicem8/U9ltwSwi6ewhqEzR/images/008-334-597-medium-draft-invoice-email-app.png?fit=max&auto=format&n=U9ltwSwi6ewhqEzR&q=85&s=caccd0894a3456e2e3da8d32aa046f51" alt="Drafting invoice email in the app" width="855" height="570" data-path="images/008-334-597-medium-draft-invoice-email-app.png" />](/images/008-334-597-draft-invoice-email-app.png)

### How to send invoices for online payment, from the office

To send clients their invoice when using the ServiceM8 desktop app:

1. Ensure the job's status is updated to Completed;
2. Finalise your billable items;
3. Click 'Produce Invoice' and review;
4. Click 'Email' — this will automatically insert your default invoice email template, and attach the invoice PDF; then
5. Review your email, and Send.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/008-334-599-medium-Screenshot%202024-05-16%20at%202.50.50%20pm.png" alt="Sending invoice from online dashboard" />](/images/008-334-599-Screenshot%202024-05-16%20at%202.50.50%20pm.png)

### How customers pay online

Your customers will only be able to pay their invoice by card, when they click/tap the link to view it online in the web browser on their mobile or computer i.e. when they click the unique link to view their invoice, included in your email/SMS, or in the invoice PDF itself:

[<img src="https://mintcdn.com/servicem8/U9ltwSwi6ewhqEzR/images/008-334-516-medium-iPhone-online-invoice-view.png?fit=max&auto=format&n=U9ltwSwi6ewhqEzR&q=85&s=f96f7f9946e5123a88c0f54fcc28c8a7" alt="Customer online invoice view on iPhone" width="855" height="570" data-path="images/008-334-516-medium-iPhone-online-invoice-view.png" />](/images/008-334-516-iPhone-online-invoice-view.png)

When a client taps 'Pay Now', they'll be prompted to enter their card details. Depending on the device they're using, they may also be presented with the option to pay via Apple Pay, or Google Pay:

[<img src="https://mintcdn.com/servicem8/U9ltwSwi6ewhqEzR/images/008-334-499-medium-iPhone-online-invoice-view-payment-portal.png?fit=max&auto=format&n=U9ltwSwi6ewhqEzR&q=85&s=32d5641e8ab1a2d3bac2ee853d2ef15e" alt="Card payment portal with Apple Pay option" width="855" height="570" data-path="images/008-334-499-medium-iPhone-online-invoice-view-payment-portal.png" />](/images/008-334-499-iPhone-online-invoice-view-payment-portal.png)
