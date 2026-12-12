Project Proposal: Which Banking Messages Should a Person Review?
My question is: If a support team can review one in ten messages, can it find more routing mistakes
by reading the closest calls first?
I will use BANKING77, a public dataset of customer questions labeled by banking issue [1]. I will
focus on six issues: pending, failed, and declined transfers, and pending card payments, declined
card payments, and card payment fees. These categories let me compare messages that share a
transaction type (such as two transfers) with messages that share a status (such as two declined
transactions). A preliminary count found 917 training messages across these six issues. Previous
work identified potential label errors in BANKING77 [2], so I will read examples from the most
frequently confused pair before interpreting the results.
I will use Python and pandas to do some data engineering, such as lowercase each message, remove
punctuation, and count how many messages in each category contain each word. For example, I
will calculate the fraction of pending transfer messages containing the word ”waiting”. Each word
that occurs in at least five training messages will vote for the category where that fraction is highest.
Words tied across categories will cast no vote, and repeated words in a message will count once.
For each new message, the category with the most votes will be the prediction. I will break ties
using the more common training category. This gives me a rule I can inspect with a table of words
and counts.
I will test the rule on the six corresponding categories in the dataset’s separate test file. I will rank
messages by the gap between their two highest vote totals. A 3–3 tie will go to review before a
5–1 decision. Using a fixed random seed to order equal gaps, I will calculate how many mistakes
appear in the first 5%, 10%, and 20% of messages. If I selected messages at random, reviewing
10% would find 10% of mistakes on average. Comparing my results with that benchmark will
show whether close votes help staff choose what to read. I will also compare overall accuracy with
always predicting the most common training category.
I will summarize the final results in two plots: mistakes found at each review level and the category
pairs most often confused. I will include example messages to explain why the rule succeeded or
failed. The deliverables will be a reproducible Python notebook, a GitHub README, and a short
final report.
Working plan Step 1: clean and explore the data.
Step 2: implement the word rule, check ties, and evaluate the review budgets.
Step 3: inspect errors, produce the plots, and write the report
References
[1] I. Casanueva et al., Efficient Intent Detection with Dual Sentence Encoders, 2020. https://
aclanthology.org/2020.nlp4convai-1.5/
[2] C. Ying and S. Thomas, Label Errors in BANKING77, 2022. https://aclanthology.org/
2022.insights-1.19/
