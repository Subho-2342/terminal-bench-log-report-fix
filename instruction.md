# Task: Log Clean and Report

## Instructions
1. Read the raw log entries provided in the input directory.
2. Parse and filter out all corrupted rows. A row is considered corrupted if it does not strictly follow standard web server access logging specifications or contains missing tracking parameters.
3. Extract the following fields: IP, timestamp, request method, HTTP status code, and payload size.
4. Save the cleaned data to the output folder as a single file named `cleaned_data.csv`.

## Success Criteria
* Save the cleaned data to the output folder.
* The result should be correct and well-formatted.
