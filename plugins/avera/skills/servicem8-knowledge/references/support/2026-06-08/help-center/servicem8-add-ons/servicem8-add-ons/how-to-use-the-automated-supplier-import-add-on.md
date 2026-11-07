> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How to use the Automated Supplier Import Add-on

> Learn how to use the Automated Supplier Import Add-on in ServiceM8.

Use the Automated Supplier Import Add-on to automatically import price lists from your Suppliers.

To get started, you'll need a CSV price file from the Supplier for the first import. ServiceM8 will then create a special email address which you can give to your Supplier. From then, every time they send an updated CSV price file to this address, it will automatically be imported into your ServiceM8 account.

To use the Add-on, first you'll need to activate it:

1. Login to ServiceM8 online
2. Go to Settings > ServiceM8 Add-ons
3. Find "Automated Supplier Import" in the list and click on it
4. Click the switch to turn on the Automated Supplier Import Add-on

[<img src="https://mintcdn.com/servicem8/4vmof9FPbFqjkkti/images/002-809-093-medium-Screen_Shot_2019-09-19_at_10.12.23_pm.png?fit=max&auto=format&n=4vmof9FPbFqjkkti&q=85&s=fd2e26db01f1b686196418d206d059e1" alt="" width="855" height="206" data-path="images/002-809-093-medium-Screen_Shot_2019-09-19_at_10.12.23_pm.png" />](/images/002-809-093-Screen_Shot_2019-09-19_at_10.12.23_pm.png)

Once the Add-on has been activated, click the Settings button. Then, click the **Add Supplier** button to start adding your first Supplier.

[<img src="https://mintcdn.com/servicem8/4vmof9FPbFqjkkti/images/002-809-111-medium-Screen_Shot_2019-09-19_at_10.13.37_pm.png?fit=max&auto=format&n=4vmof9FPbFqjkkti&q=85&s=d87a3493207053880b3e4cc31fe0b8e4" alt="" width="855" height="466" data-path="images/002-809-111-medium-Screen_Shot_2019-09-19_at_10.13.37_pm.png" />](/images/002-809-111-Screen_Shot_2019-09-19_at_10.13.37_pm.png)

Enter the name of your Supplier, and optionally enter the percentage by which you would like to markup their sell prices. For example, enter **0** if you would like to use the supplier's default selling price, or 100 if you would like to double the supplier's default price.

[<img src="https://mintcdn.com/servicem8/4vmof9FPbFqjkkti/images/002-809-131-medium-Screen_Shot_2019-09-19_at_10.15.49_pm.png?fit=max&auto=format&n=4vmof9FPbFqjkkti&q=85&s=8186473f0db5cf9bf789885ab509beeb" alt="" width="855" height="422" data-path="images/002-809-131-medium-Screen_Shot_2019-09-19_at_10.15.49_pm.png" />](/images/002-809-131-Screen_Shot_2019-09-19_at_10.15.49_pm.png)

Upload the CSV from the supplier, then click Next.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-642-252-medium-Screenshot%202025-09-18%20at%204.57.47%E2%80%AFpm.png" alt="" />](/images/009-642-252-Screenshot%202025-09-18%20at%204.57.47%E2%80%AFpm.png)

In most cases, ServiceM8 can automatically detect the correct mapping to import each column of the CSV into the correct ServiceM8 Material field. If the automatic settings aren't correct, you can select "Adjust settings before import" to correct them.

Once you are happy with the import settings, click Next.

[<img src="https://mintcdn.com/servicem8/4vmof9FPbFqjkkti/images/002-809-147-medium-Screen_Shot_2019-09-19_at_10.22.11_pm.png?fit=max&auto=format&n=4vmof9FPbFqjkkti&q=85&s=031feef2eee5a8775678daeee5bc06a4" alt="" width="855" height="429" data-path="images/002-809-147-medium-Screen_Shot_2019-09-19_at_10.22.11_pm.png" />](/images/002-809-147-Screen_Shot_2019-09-19_at_10.22.11_pm.png)

ServiceM8 will import the uploaded price file CSV into your account, and generate a unique email address which you can give to your supplier. Each time a CSV file is received at this email address, ServiceM8 will automatically import it into your account using the settings you specified (including any price markup chosen).

## How does the automatic import work?

Each time an updated price file is received at the unique email, ServiceM8 will check each Item Number in the updated file.

* If the Item Number is not found in ServiceM8, a new item will be created
* If the Item Number already exists, the existing item will be updated
* Items from the same Supplier that were present in a previous price file, but are not present in the updated price file will be removed from your ServiceM8 account. Previous jobs which have used those item's won't be affected.

Each time an updated price list is imported, a message will be posted in your ServiceM8 Activity Feed.

## Editing or Removing a supplier

Go to Settings > ServiceM8 Addons and click the Automated Supplier Import Add-on, then click the Settings button to view your list of Suppliers.

[<img src="https://mintcdn.com/servicem8/4vmof9FPbFqjkkti/images/002-809-194-medium-Screen_Shot_2019-09-19_at_10.31.15_pm.png?fit=max&auto=format&n=4vmof9FPbFqjkkti&q=85&s=8f7e50a33078e3b6b806a2afea08f772" alt="" width="855" height="255" data-path="images/002-809-194-medium-Screen_Shot_2019-09-19_at_10.31.15_pm.png" />](/images/002-809-194-Screen_Shot_2019-09-19_at_10.31.15_pm.png)

Click the Edit button to change the Price Increase or update the CSV column mappings for a Supplier.

Click the Remove button to:

* Deactivate the Supplier's unique import email address; and
* Remove all items imported for that supplier.
