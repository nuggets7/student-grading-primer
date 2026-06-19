# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
The edge case is that a user might request the stats of students when the students database is empty, which would cause a division by 0 error when calculating the average, as we divide by length.
2) How you have accounted for this in your implementation
We first check if we can actually fetch students from the database, and return with an error code of 404 if there are no students. I chose this rather than setting all results to 0, as that might confuse the user into thinking that all students got a result of 0.