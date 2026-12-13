# Behind on Retirement at 50?

Reader resources for *Behind on Retirement at 50? How to Find Your Savings Gap, Invest Your 401(k), and Compare Retirement Dates* by Ming Che Lee, Ph.D.

## Download the companion kit

Open the [complete reader companion ZIP](Behind_on_Retirement_at_50_Reader_Companion.zip) and use the file's download button. Extract the ZIP to keep the workbook, Python cases, and AI exercise together in their own folders. The ZIP includes its own instructions.

| Resource | What to do with it |
| --- | --- |
| [Editable Excel workbook](Retirement_Plan.xlsx) | Compare savings paths, investment costs, and a market shock. |
| [Python calculator](retirement_plan.py) and [example CSV](example_cases.csv) | Save both files together to run the four worked cases. |
| [AI prompt and manual check](AI_Prompt.txt) | Read a fictional 401(k) match rule and check the answer by hand. |

## Check the workbook first

Open the **Retirement plan** tab in Excel or LibreOffice Calc. The example starts with $40,000 at age 52 and assumes 0% growth. At $500 per month through age 67 the balance is $130,000. At $800 a month through age 67 it is $184,000. At $800 a month through age 69 it is $203,200. The illustrated spending gap is $800 a month. Change the blue input cells to compare your own assumptions. The **Fund comparison** tab has a separate cost and market shock example.

## Run the Python version

Use Python 3.10 or later. No packages are required. If you downloaded the two Python files individually, open a terminal in that folder and run `python3 retirement_plan.py` on macOS or `py -3 retirement_plan.py` on Windows. If you extracted the ZIP, open the terminal in its `python` folder and use the same command. The program finds the default CSV beside it. Compare the printed results with the workbook example.

## Check the AI exercise

Maya's fictional plan counts $300 of her $500 monthly contribution and matches half, or $150. The file provides the complete excerpt, prompt, and hand check. If you practice with your plan, remove identifiers and verify every number against the original plan document.

These examples use fictional U.S. households and are for education. They do not provide individualized financial, investment, tax, or trading advice.
