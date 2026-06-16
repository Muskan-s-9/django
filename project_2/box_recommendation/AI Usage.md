# **AI Usage Report**

## **1\. AI Tool(s) Used**

* ChatGPT (OpenAI)

## **2\. Prompts Given**

### **Prompt 1**

How to fit products into a shipping box based on product dimensions, weight, and box dimensions

### **Prompt 3**

Create a Django template for selecting products and recommending a suitable shipping box.

## **3\. Output Accepted**

* Basic box recommendation algorithm based on dimensions and weight.  
* Suggestions for displaying recommendation results on the webpage.

## **4\. Output Rejected or Modified**

* The AI initially suggested multiplying product dimensions by quantity (e.g., required\_length \+= product.length \* quantity) to determine the required box size.  
* This approach assumes that multiple units of the same product are arranged in a straight line and may overestimate the required dimensions.  
* The logic was reviewed and adjusted based on the assignment requirements and manual testing.  
* Some generated code snippets were simplified and adapted to fit the project's structure.

## **5\. Mistakes the AI Made**

* The AI suggested dimension calculations that did not accurately represent real-world packing scenarios.  
* The recommendation logic could fail when product quantity increased because dimensions were multiplied directly by quantity.  
* The AI attempted to add custom values to a Django model instance using dictionary syntax, which is not valid for Django model objects.

## **6\. How the Final Code Was Verified**

* Products and boxes were created in the database and tested through the web interface.  
* Different product quantities were selected and submitted through the form.  
* The recommended box was verified against the product dimensions and weight constraints.  
* Edge cases were tested, including:  
  * No products selected.  
  * Product quantities greater than one.  
  * Orders that exceed available box dimensions.  
  * Orders that exceed box weight limits.  
* Debug statements were used during development to verify dimension and weight calculations.  
* The final recommendation results were manually reviewed to ensure correctness.

