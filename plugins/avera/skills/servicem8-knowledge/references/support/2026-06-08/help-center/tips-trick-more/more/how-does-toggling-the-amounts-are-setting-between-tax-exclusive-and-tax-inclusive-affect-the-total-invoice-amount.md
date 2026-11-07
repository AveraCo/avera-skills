> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How does toggling the “Amounts are” setting between Tax Exclusive and Tax Inclusive affect the Total Invoice amount?

> Understand how toggling the “Amounts are” setting between Tax Exclusive and Tax Inclusive affect the Total Invoice amount in ServiceM8.

Changing between "Tax Inclusive" and "Tax Exclusive" pricing can result in the job total changing, if a line item’s "inclusive" price can't be achieved by applying tax to the "exclusive" price.

**For example:**

* "Amounts are" is set to "Tax Inclusive"
* An item has a unit price of \$1.15 inc tax. The tax rate is 10%.
* A user changes "Amounts are" to "Tax Exclusive"
* ServiceM8 will attempt to calculate the ex-tax price, which results in the same total price.
* Ex-tax price = $1.15 / (1 + 10/100) = $1.045454545
* Now we need to round this to 2 decimal places. Ex-tax price = \$1.05.
* Next we apply the 10% tax. Total price = $1.05 \* (1 + 10/100) = $1.05 + $0.105 = $1.155
* Now we need to round that total price to 2 decimal places.
* The new total price is $1.16, which is different to the original total price of $1.15.

## Setting Tax Inclusive vs Exclusive in the Legacy Job Card

**In the Quotes & Invoicing tab of a job card, click 'Show Tax':**

<img src="https://mintcdn.com/servicem8/8wSrqKlkp8UNiPn-/images/003-637-580-4bc6f89e-c933-4554-ad53-d9f5995e4bb4.png?fit=max&auto=format&n=8wSrqKlkp8UNiPn-&q=85&s=a51372a2423f723d2350c2b8933f6263" alt="" width="839" height="319" data-path="images/003-637-580-4bc6f89e-c933-4554-ad53-d9f5995e4bb4.png" />

**Select "Tax Exclusive" or "Tax Inclusive" from the drop-down list:**

[<img src="https://mintcdn.com/servicem8/8wSrqKlkp8UNiPn-/images/003-637-592-medium-fba6c037-f7ae-4064-8e50-15618e82b12b.jpg?fit=max&auto=format&n=8wSrqKlkp8UNiPn-&q=85&s=6f8ac5b90043f5d8879453d07955f11f" alt="" width="855" height="319" data-path="images/003-637-592-medium-fba6c037-f7ae-4064-8e50-15618e82b12b.jpg" />](/images/003-637-592-fba6c037-f7ae-4064-8e50-15618e82b12b.jpg)

**Example: total invoice amount with "Tax Inclusive"**

[<img src="https://mintcdn.com/servicem8/8wSrqKlkp8UNiPn-/images/003-637-594-medium-8c5b00fd-1663-42e9-9dbd-c93d654778ee.jpg?fit=max&auto=format&n=8wSrqKlkp8UNiPn-&q=85&s=c602b428fbbeefadfb57f957f098449c" alt="" width="855" height="342" data-path="images/003-637-594-medium-8c5b00fd-1663-42e9-9dbd-c93d654778ee.jpg" />](/images/003-637-594-8c5b00fd-1663-42e9-9dbd-c93d654778ee.jpg)

**Example: total invoice amount with "Tax Exclusive"**

[<img src="https://mintcdn.com/servicem8/8wSrqKlkp8UNiPn-/images/003-637-596-medium-2ef9c2df-f5e7-44ef-96b2-3c79adb73c37.jpg?fit=max&auto=format&n=8wSrqKlkp8UNiPn-&q=85&s=83951d09242b11c47389418bfc9bbf7a" alt="" width="855" height="345" data-path="images/003-637-596-medium-2ef9c2df-f5e7-44ef-96b2-3c79adb73c37.jpg" />](/images/003-637-596-2ef9c2df-f5e7-44ef-96b2-3c79adb73c37.jpg)

PLEASE NOTE:

* This setting doesn't just switch between showing the prices with/without tax — it does actually re-calculate the prices to maintain the total invoice amount. However due to rounding, the exact total price cannot always be maintained and depending on the exact amounts, sometimes it will differ.
* **It is recommended that you do not regularly switch between tax inclusive and tax exclusive pricing.** It's best to select the method that matches how you price your jobs, and leave it that way.
* Toggling this setting won't affect or change billing on existing jobs, however it will change the default inclusive/exclusive tax setting for new jobs.
* The “Amounts are” setting is a single setting shared by all staff in the account, and changing the setting will affect other staff logins.

## Setting Tax Inclusive vs Exclusive in the Enhanced Job Card

With the new Enhanced Job Card (introduced September 2024), to switch the way you set this account-wide preference has moved to Account > Settings > Preferences > Invoicing > Set whether item prices include \[GST]:

[<img src="https://mintcdn.com/servicem8/DG-LHZj3gEvtKSVX/images/009-123-690-medium-d87490a0-c4de-4403-ba66-c7742139b7c5.png?fit=max&auto=format&n=DG-LHZj3gEvtKSVX&q=85&s=8fecf9707f71aac038d0a101822c5f77" alt="" width="855" height="187" data-path="images/009-123-690-medium-d87490a0-c4de-4403-ba66-c7742139b7c5.png" />](/images/009-123-690-d87490a0-c4de-4403-ba66-c7742139b7c5.png)
