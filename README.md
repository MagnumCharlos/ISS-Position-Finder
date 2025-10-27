# ISS-Position-Finder

My most difficult Project so far. I used an [api that gives you info about the ISS](https://wheretheiss.at/w/developer), filtered out the position, resend an request once a second to get updates and put everything in 2 Python Lists. One for LONG and one for LAT. Then i used matplotlib to plot it everything on a scattergraph. It ran for like 15 minutes with 480 requests and 880 listitems across both lists. I expected that the endresult would look good but this came out:<img width="910" height="785" alt="responce py-result" src="https://github.com/user-attachments/assets/75645f03-5c29-4d04-82d9-8fb069aed8bf" />

Yeah I know. And i also know that the way i did it was probably the worst way to do it(besides storing every item seperatly in a string)

The entire project was also frankensteined together with stackoverflow, W3schools and [dataquest](https://www.dataquest.io/blog/api-in-python/). You might even find variable names from those sources in the code because i was to lazy to change them
