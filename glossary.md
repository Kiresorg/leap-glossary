# Technology and Finance Glossary

Each entry follows this pattern. The README explains how to change them.

    **term:** the definition.
    *Example:* an example.
    *Other meaning:* a short note, if the word also means something else.

## 0-9

**401(k):** in the US, a retirement savings plan offered by an employer. Part of each paycheck goes into it and is invested.  
*Example:* A person puts 5% of every paycheck into their 401(k).

**24/7:** 24 hours a day, 7 days a week, without closing.  
*Example:* A crypto market is open 24/7, so a person can trade at 3 a.m. on a Sunday. A stock exchange closes overnight and on weekends.

## A

**absolute path:** a file path (the text that says where a file is stored) that starts from the very top of the file system, so it means the same thing no matter which folder you are working in. Compare *relative path*.  
*Example:* `/home/ana/recipes/soup.txt` is an absolute path on a Linux computer.

**abstract class:** in object-oriented programming, a class (a description of a type of thing) that is used only as a basis for creating other classes. Objects are not created from it directly.  
*Example:* A program has an abstract class named `Vehicle`. The classes `Car` and `Bicycle` are based on it, and the program creates cars and bicycles, but never a plain "vehicle".

**abstraction:** hiding the details of how something works, so that a person or program only has to deal with what it does.  
*Example:* A driver presses the brake pedal to stop a car. The driver does not need to know how the brakes work inside.

**abuse case:** a description of how someone might deliberately misuse a system, together with how the system should refuse. It is written from the attacker's side, as opposed to a use case, which describes normal use.  
*Example:* "A visitor changes the account number in the web address to see another person's bill. The system refuses and shows nothing."

**acceptance criteria:** the conditions a piece of work must meet to be accepted as done, written clearly enough that anyone can check them.  
*Example:* For a "reset my password" feature, one of the acceptance criteria could be: "The reset link stops working after 30 minutes."

**ACCEPTED:** the order status that means the order has passed its checks and been recorded, but has not been carried out yet. An accepted order can still be canceled.  
*Example:* A buyer offers $50 for a share that is selling for $52. The order is ACCEPTED, and waits.

**Accepted (milestone):** the point in an order's life when it has passed every check and the broker records it as a firm commitment, before trying to carry it out.  
*Example:* An order to buy 5 shares passes the checks at 10:02. The broker writes it in its records at once, and only then looks for a price.

**access key (AWS):** a pair of values, an ID and a secret, that lets a program use an Amazon Web Services account without a person signing in. It must be protected like a password, because anyone who has it can use it.  
*Example:* A backup program uses an access key to copy files into the account every night.

**access token:** a piece of data that a program sends with each request to prove that it is allowed to make that request. It usually stops working after a short time.  
*Example:* After a person signs in to a photo app, the app receives an access token. It sends that token each time it asks for the person's photos.  
*Other meaning:* In programming languages, a "token" is a single piece of code, such as a name, a number or a symbol like +.

**accessibility:** how well people with different abilities can use something, including people who cannot see a screen, hear sound or use a mouse.  
*Example:* A web page gives every picture a text description, so that software can read it aloud to a person who is blind.

**account:** a record that a business keeps for one customer, showing what that customer has and what they have done.  
*Example:* A customer's brokerage account shows $500 in cash and 10 shares.

**ACID:** four guarantees that a database makes about a transaction (a group of changes treated as one). Atomic: all of the changes happen, or none do. Consistent: the database's rules still hold afterward. Isolated: transactions running at the same time do not interfere with each other. Durable: once saved, the changes are not lost.  
*Example:* Money is moved from savings to checking. If the power fails halfway through, neither balance changes.

**activity diagram:** a drawing that shows the steps in a process, the order they happen in, and who does each one. It is one of the standard diagrams of UML (Unified Modeling Language, a set of standard drawings for describing software).  
*Example:* An activity diagram of a library loan shows the reader requesting a book, the clerk finding it, and then two paths: "available" and "not available".

**actor:** in a use case (a description of how a system is used to reach a goal), a role that interacts with the system. An actor can be a person or another system.  
*Example:* For a cash machine, "customer" is an actor. So is the bank's computer system, which the machine asks for the balance.

**Actuator:** a part of Spring Boot (a set of tools for building Java programs) that adds ready-made web addresses for checking on a running program.  
*Example:* A monitoring tool calls `/actuator/health` every minute, and the program answers that it is up.

**ADR (architecture decision record):** a short document that records one important design decision, the reasons for it, and what follows from it.  
*Example:* "We will store orders in a relational database, because orders and customers are closely linked. We accept that this will be harder to spread across many computers."

**advised (investing):** describes investing where a professional recommends investments to the client, or chooses them on the client's behalf. Compare *self-directed*.  
*Example:* A client tells an adviser that they plan to retire in ten years. The adviser recommends what to buy.

**aggregate function:** in SQL (the language used to work with databases), a function that takes many rows and produces one value from them. `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` are aggregate functions.  
*Example:* `SUM(price)` adds up the prices of every item on a receipt and gives one total.

**aggregation (UML):** in a class diagram, a "has a" relationship in which the part can exist without the whole. Compare *composition*.  
*Example:* A team has players. If the team breaks up, the players still exist.

**Agile:** a way of managing projects in which work is done in short cycles. The results are reviewed after each cycle and the plan is adjusted, as opposed to planning everything at the start and then following that plan to the end.  
*Example:* A group designing a park opens one path first, watches how people use it, and then decides what to build next.

**AI assistant:** a program that uses artificial intelligence to answer questions and do tasks that a person describes in everyday language. Its answers can be wrong, so a person has to check them.  
*Example:* A cook asks an AI assistant to change a recipe for four people into one for ten, then checks the amounts before shopping.

**alarm (CloudWatch):** in Amazon Web Services, a rule that watches one measurement and signals when it goes past a set limit.  
*Example:* An alarm sends an email when a server has been more than 90% busy for five minutes.

**ALB (Application Load Balancer):** an Amazon Web Services product that receives web requests at one address and shares them out among several copies of a program.  
*Example:* Three copies of a ticket-sales program are running. The load balancer sends each new visitor to one of them, so no copy is overloaded.

**alpha:** describes an early version of a program that is tested by people inside the organization creating it, before anyone outside sees it. Compare *beta*.  
*Example:* The staff of a game company play the alpha version for a month and report the problems they find.

**analytical store:** a separate database that holds a copy of data for reporting and study, so that large reports do not slow down the database that runs the daily business.  
*Example:* A store copies its sales into an analytical store each night. Managers run their yearly reports there, while the cash registers keep using the main database.

**Angular:** a framework (a ready-made set of code that a program is built on) for creating the parts of a web application that a person sees and uses. It is made by Google and uses the TypeScript language.  
*Example:* A travel company builds its booking screens with Angular.

**annotation (wireframe):** a numbered note on a wireframe (a simple drawing of a screen) that explains something the drawing cannot show.  
*Example:* Next to a quantity box: "1. Whole numbers only. The total updates each time this number changes."

**anonymous function:** a function (a set of instructions that performs one task) that is written without a name, usually because it is needed in only one place. It is also called a *lambda*.  
*Example:* In JavaScript, `x => x * 2` is an anonymous function that doubles a number.

**API (Application Programming Interface):** the part of a program that lets other programs give it information, ask it for information, or ask it to do something. It sets out what can be asked for and how to ask.  
*Example:* A weather service has an API. A travel app sends it the name of a city, and the service sends back the forecast.

**API contract:** a published description of an API: every request it accepts, what it sends back, and how it can fail. Programmers on both sides rely on it.  
*Example:* The contract for a weather API says that a request must include a city name, and that the reply will include a temperature in degrees.

**append-only:** describes a record that can only be added to. Nothing already in it can be changed or removed.  
*Example:* A ship's log is append-only. If an entry is wrong, the officer writes a new line that corrects it, and does not erase the old one.

**approval (pipeline):** a point in an automated release process where the work stops until a named person agrees that it can continue.  
*Example:* A new version of a website is built and tested automatically. It then waits until the release manager clicks "Approve".

**architecture:** the overall design of a computer system: what its main parts are, what each part does, and how the parts work together.  
*Example:* The architecture of an online store could be a website, a program that handles orders, and a database that holds the products.

**Argon2:** a method of turning a password into a scrambled value that cannot be turned back. It is deliberately slow and uses a lot of memory, so that guessing many passwords takes too long to be worthwhile.  
*Example:* A site stores only the Argon2 result of each password. A thief who copies the database does not get the passwords.

**argument:** a value that is given to a function when the function is used. The function's description names the input it expects, which is called a parameter. The argument is the actual value supplied.  
*Example:* In `add(2, 3)`, the arguments are 2 and 3.  
*Other meaning:* In everyday English, an argument is a disagreement, or a reason given to support an opinion.

**argument (command line):** a word typed after a command that tells it what to work on.  
*Example:* In `cat notes.txt`, the argument is `notes.txt`.

**array:** a collection of data items kept in order, where each item can be found by its position.  
*Example:* An array of days could hold "Monday", "Tuesday" and "Wednesday". In many programming languages the first position is number 0, so item 0 is "Monday".

**artifact (build):** a file produced by building a program, ready to be stored, tested or installed.  
*Example:* Building a Java program produces one file named `store.jar`. That file is the artifact.

**as-is process:** the way a piece of work is done today, described before any change is made. Compare *to-be process*.  
*Example:* "The customer phones, the clerk writes the order on paper, and the order is typed in that evening."

**ask:** the lowest price at which anyone is currently offering to sell something. Compare *bid*.  
*Example:* Three people are offering to sell the same share, at $10.05, $10.07 and $10.10. The ask is $10.05.

**asset:** anything a person or business owns that has value.  
*Example:* A house, a savings account and 10 shares of a company are all assets.

**asset class:** a group of investments that have similar characteristics and tend to behave in similar ways.  
*Example:* Stocks are one asset class and bonds are another.

**async (keyword):** in JavaScript, a word placed before a function to show that the function may have to wait for something slow. Other work can go on while it waits.  
*Example:* A function that downloads a photo is marked `async`, so the page still responds to clicks during the download.

**asynchronous:** describes tasks where one can start before another has finished, without waiting for it. Compare *synchronous*.  
*Example:* A person puts a wash on and then cooks dinner. The cooking does not wait for the wash to finish.

**atomic:** describes a group of changes that either all happen or do not happen at all.  
*Example:* A seat booking takes the payment and reserves the seat. If the payment fails, the seat is not reserved.  
*Other meaning:* In science, "atomic" means to do with atoms.

**audit record:** one entry in an audit trail, saying what happened, when, and who or what did it.  
*Example:* "March 3, 14:05: J. Lopez changed the delivery address on order 118."

**audit trail:** the complete record of what happened to something, in order, so that it can be checked later.  
*Example:* A hospital can see every person who opened a patient's file, and when.

**auth service:** a program that checks who users are when they sign in, and gives them proof of identity that other programs will accept. "Auth" is short for "authentication".  
*Example:* A person signs in once through the auth service, and then uses both the calendar and the email without signing in again.

**authentication:** proving who you are. Compare *authorization*.  
*Example:* A person types a user name and password to sign in to their email.

**authorization:** deciding what a person or program is allowed to do, once it is known who they are. Compare *authentication*.  
*Example:* Two people sign in to the same payroll system. One can only view their own pay, and the other can change everyone's.

**Availability Zone:** in Amazon Web Services, one or more data centers (buildings full of computers) with their own power and network, separate from the others in the same area. If one zone fails, the others can keep working.  
*Example:* A company runs one copy of its website in each of two Availability Zones. When one loses power, the other copy keeps serving visitors.

**available cash:** the money in an account that can be used right now, after setting aside money already committed to something else.  
*Example:* An account holds $500, but $200 is set aside for an order that is waiting. The available cash is $300.

**average cost:** the average price paid for each unit of something that was bought at different prices. It is the total paid divided by the number of units held.  
*Example:* A person buys 10 shares at $20 and 10 more at $30. They paid $500 for 20 shares, so the average cost is $25.

**await (keyword):** in JavaScript, a word that makes a function pause until a slow operation has finished and its result is ready. The rest of the program can keep working.  
*Example:* `const photo = await download(url)` waits for the photo to arrive before the next line runs.

**AWS (Amazon Web Services):** a business owned by Amazon that rents out computers, storage and other computing services over the internet.  
*Example:* A small company stores its files on AWS and pays each month for the space it uses.

## B

**back end:** the parts of a website or program that do the work behind the scenes and that the user does not see. Compare *front end*.  
*Example:* A shopper clicks "Buy". The back end checks the stock and saves the order in a database.

**Background (Gherkin):** in a Gherkin file (a plain-text file of test examples), the opening section that sets up the starting conditions shared by every example in the file.  
*Example:* "Background: Given a library member with no overdue books."

**backlog:** an ordered list of the work a team might do, with the most important items at the top.  
*Example:* A team's backlog has "Let users reset their password" first and "Add a dark color theme" tenth.

**balance check (DFD):** a check that two data flow diagrams of the same system, one simple and one more detailed, show the same information entering and leaving.  
*Example:* The simple diagram shows "payment" coming in, but the detailed one does not. The check has found a mistake.

**base currency:** the first currency named in a currency pair. The price of the pair says how much of the second currency is needed to buy one unit of the first.  
*Example:* In EUR/USD, the euro is the base currency. A price of 1.10 means that one euro costs $1.10.

**base href:** a setting in a web page that tells the browser which address the page's links and files start from.  
*Example:* A site is moved from `example.com/` to `example.com/shop/`. Its base href is changed to `/shop/` so that its links still work.

**batch:** a group of items that are processed together, as opposed to one at a time as each arrives.  
*Example:* A bakery collects the day's online orders and prints all the labels at 5 p.m. as one batch.

**batch job:** a program that processes a group of items together without a person guiding it, often on a schedule.  
*Example:* Every night at 2 a.m., a batch job works out the interest on every savings account.

**batch window:** the period of time set aside for batch jobs to run, usually when the system is least busy.  
*Example:* A bank's batch window is from midnight to 5 a.m. All the nightly work must finish before the branches open.

**bcrypt:** a method of turning a password into a scrambled value that cannot be turned back. It is deliberately slow, so that guessing many passwords takes too long to be worthwhile.  
*Example:* A site stores the bcrypt result of a password. At each sign-in, it scrambles what the person typed and compares the two results.

**bearer token:** an access token that works for whoever holds it, with no other proof asked for. That is why it must be kept secret.  
*Example:* A bearer token is like a movie ticket with no name on it. Anyone who has the ticket can use it.

**behavior:** in object-oriented programming, the things that an object can do. Compare *state*.  
*Example:* A `Dog` object could have the behaviors "bark" and "sit".

**beta:** describes a version of a program that is given to a limited number of real users for testing before its full release. Compare *alpha*.  
*Example:* A company lets 500 customers try the beta version of its new app and tell it about any problems.

**bid:** the highest price that anyone is currently offering to pay for something. Compare *ask*.  
*Example:* Three people want to buy the same share, at $10.00, $9.98 and $9.95. The bid is $10.00.

**black box:** something where you can see what goes in and what comes out, but not what happens inside.  
*Example:* For most people, a microwave oven is a black box. Cold food goes in and hot food comes out.

**blast radius:** how much would be affected if one thing failed or one password or key were stolen.  
*Example:* A stolen key that opens one mailbox has a small blast radius. A stolen key that opens every apartment has a large one.

**blocker:** something that stops a person or a team from going on with their work.  
*Example:* A painter can't start on the kitchen, because the paint hasn't arrived. The missing paint is a blocker.

**blocking:** describes an operation that makes the program stop and wait until the operation has finished. Compare *non-blocking*.  
*Example:* A person on hold with the phone to their ear, doing nothing else, is in a blocking wait.

**blotter:** a list of orders or trades in the order they happened, with the details and result of each.  
*Example:* A blotter shows: "10:02, buy 5 shares, FILLED at $20. 10:15, sell 2 shares, REJECTED."

**board:** a display of a team's tasks, arranged in columns that show how far along each one is.  
*Example:* A board has the columns "To do", "In progress" and "Done". A card moves from left to right as the work gets done.

**body (HTTP):** the part of a web request or response that carries the main content, as opposed to the headers, which carry information about it.  
*Example:* A person submits a sign-up form. The name and email address they typed travel in the body of the request.

**bond:** a loan that an investor makes to a company or government. The borrower agrees to pay the money back on a set date, and usually pays interest until then.  
*Example:* A person buys a $1,000 bond that pays 4% a year for five years. They receive $40 each year, and get the $1,000 back at the end.  
*Other meaning:* In everyday English, a bond is a close connection between people.

**Booked (milestone):** the point in an order's life when the finished trade has been written into the client's records, so that their cash and holdings are up to date.  
*Example:* A client buys 5 shares at $20. When the trade is booked, their cash goes down by $100 and their holding goes up by 5 shares.

**booking:** updating the records after a trade is made: the client's holding, the client's cash and the record of the trade itself.  
*Example:* After a sale of 2 shares at $30, booking takes 2 shares off the holding, adds $60 to the cash and saves the details of the trade.

**books and records:** the documents that a financial firm is required by law to create and keep, such as its orders, trades, account records and business messages.  
*Example:* A regulator asks a broker for every order it received on March 3. The firm must be able to produce them.

**boolean:** a type of data that has only two possible values: true or false.  
*Example:* `isRaining` could be a boolean. It is either true or false.

**boundary value:** a value at the very edge of a rule, where the result changes from one thing to another.  
*Example:* A ride is open to people who are at least 120 cm tall. The boundary value is 120. A tester would check 119, 120 and 121.

**boundary value analysis:** choosing test values at the edges of a rule and just beyond them, because mistakes are often found there.  
*Example:* A form accepts ages from 18 to 65. The tester tries 17, 18, 65 and 66.

**BPMN (Business Process Model and Notation):** a standard set of symbols for drawing how work gets done, so that business and technical people can read the same drawing.  
*Example:* In BPMN, a circle marks the start or end of a process, a rounded rectangle is a task, and a diamond is a point where the path divides.

**branch (program):** one of two or more possible sets of instructions in a program. The computer carries out only one of them, depending on a condition.  
*Example:* A food ordering program asks, "Pickup or delivery?" One branch shows the restaurant's address. The other asks for the customer's address.

**branch protection:** a setting that stops people from changing the main version of a project directly. Changes must first meet set conditions, such as being approved by another person.  
*Example:* A writer tries to save straight to the main copy and is refused. The change has to be reviewed first.

**branch (version control):** a separate line of work on a set of files, where changes can be made without affecting the main version. When the changes are ready, they can be combined into the main version.  
*Example:* Two people are editing a cookbook. One makes a branch to rewrite the dessert chapter, while the other keeps correcting the main version.  
*Other meaning:* In a computer program, a branch is one of two or more possible sets of actions the program may take.

**branching:** in a computer program, choosing between two or more possible paths, depending on a condition.  
*Example:* "If it is raining, take an umbrella. If not, take sunglasses."

**branching strategy:** a team's agreement on how it will use branches: when to create one, what to name it, how long to keep it and how to combine it into the main version.  
*Example:* "Every task gets its own branch, named after the task. No branch lasts more than three days."

**BRD (Business Requirements Document):** a document that sets out what a business needs from a project and why, in business language, without saying how to build it.  
*Example:* "Customers must be able to return an item without phoning us, because calls about returns take up a third of our staff time."

**break (reconciliation):** a difference between two records that should match, found when the records are compared.  
*Example:* A shop's records say it sold 40 tickets, but the bank shows payments for 39. The missing payment is a break, and someone has to find out why.

**breakpoint:** a marker placed on an instruction in a program that tells the computer to pause there, so the programmer can see what the program is doing at that moment.  
*Example:* A total is coming out wrong. The programmer puts a breakpoint on the line that adds the tax, and looks at the numbers when the program pauses.

**broker:** a person or company that buys and sells investments on behalf of customers.  
*Example:* A person tells their broker to buy 10 shares. The broker finds a seller and completes the purchase for them.  
*Other meaning:* In messaging software such as Kafka, a broker is a server that stores messages and passes them on.

**browser console:** a panel built into a web browser that shows messages and errors from a web page, and lets a programmer type instructions to it.  
*Example:* A button does nothing when clicked. The programmer opens the console and sees "Error: price is not defined".

**bucket (storage):** in cloud storage, a named container that holds files. Permissions can be set for the whole bucket.  
*Example:* A photographer keeps all of one client's photos in a bucket named `lopez-wedding`.  
*Other meaning:* More generally, a bucket is any category that similar information is grouped into, such as "Groceries" for receipts.

**budget (AWS Budgets):** in Amazon Web Services, a spending limit that sends a warning when costs reach it, or are expected to.  
*Example:* A student sets a budget of $20 a month and gets an email when the cost reaches $16.

**buffer:** a place in a computer's memory where data is held for a short time while it moves from one place to another, usually because the two work at different speeds.  
*Example:* A video app downloads the next 30 seconds into a buffer, so the picture does not freeze if the connection slows down.

**bug:** an error in a computer program that stops it from working properly.  
*Example:* A calculator app gives 5 as the answer to 2 + 2. It has a bug.

**build:** to turn source code (the instructions a programmer writes) into something that can be run or installed. The result is also called "a build".  
*Example:* A programmer changes three files and then builds the program, which produces a new version to test.

**business day:** a day when banks and financial markets are open for business. In the US this is normally Monday to Friday, except holidays.  
*Example:* Friday is a business day. If the following Monday is a holiday, the next business day is Tuesday.

**business key:** an identifier that people in a business use for something, as opposed to one that the database makes up for its own use. Compare *surrogate key*.  
*Example:* A library uses the ISBN printed on a book as its business key.

**business reference:** another name for a *business key*.

**business requirements specification:** a document that states what a system must do for a business, without saying how it should be built.  
*Example:* "The system must show customers when their parcel will arrive." It does not say which software to use.

**business rule:** a statement of what a business does or does not allow.  
*Example:* "A member may borrow no more than six books at a time."

**buy:** in trading, to pay money and receive an investment in return. Also, one of the two sides of an order. The other is *sell*.  
*Example:* A person places an order to buy 10 shares. If it is filled, their cash goes down and their holding goes up.

**buying power:** the total amount an investor can spend on new investments right now. In an account that does not borrow money, it is the cash available. In an account that can borrow from the broker, it is higher.  
*Example:* An account that cannot borrow has $300 available. Its buying power is $300, which is enough for 6 shares at $50.

**bytecode:** code that has been converted from source code into a form designed to be read by an interpreter program, as opposed to directly by the computer's processor.  
*Example:* The Java compiler turns `Hello.java` into a bytecode file named `Hello.class`. The Java Virtual Machine then runs that file.

## C

**call:** to make a function or other small program run. The program that makes the call usually waits for it to finish and then carries on.  
*Example:* A program calls a function named `calculateTax`, gets the answer back and prints it on the receipt.  
*Other meaning:* In finance, a call is a contract that gives its owner the right to buy something at a set price.

**call stack:** the list a computer keeps of the functions that are currently running and which one called which. The most recent is at the top.  
*Example:* `printBill` calls `addTax`, which calls `roundUp`. While `roundUp` is running, the call stack holds all three, with `roundUp` on top.

**callback:** a function that is handed to another piece of code, to be called later when something happens or when some work is finished.  
*Example:* A program tells a download tool, "When the file arrives, run `showPhoto`." Here `showPhoto` is the callback.

**cancel request:** an instruction from a client to stop an order before it is carried out. It succeeds only if the order has not been filled first.  
*Example:* A client asks to cancel an order at 10:05, but it was filled at 10:04. It is too late to cancel.

**CANCELLED:** the order status that means the order was stopped after it was accepted and before it was filled, by the client or by the platform. Nothing was bought or sold.  
*Example:* A client's order to buy at $50 has been waiting all morning. They change their mind, and the order becomes CANCELLED.

**candidate architecture:** a first proposal for how a system will be designed, made early, when much is still unknown. It is expected to change.  
*Example:* On the first day, a team sketches a website, one program and one database. A month later it has split the program into two.

**capacity:** how much work a team can take on in a given period, allowing for time off and other duties.  
*Example:* A team of four has one person on vacation this week, so it plans three people's worth of work.

**capstone:** a final project in which students use what they have learned in the whole course.  
*Example:* At the end of a cooking course, each student plans, cooks and serves a full meal.

**cardinality:** how many of one thing can be related to how many of another.  
*Example:* One mother can have many children, but each child has one birth mother. That is a "one to many" cardinality.

**case-sensitive:** describes a system that treats capital and lowercase letters as different.  
*Example:* If passwords are case-sensitive, "Sunshine" and "sunshine" are two different passwords.

**cash balance:** the amount of money in an account at a given moment.  
*Example:* A client deposits $500 and spends $120. The cash balance is $380.

**cash movement:** one change to the amount of money in an account, either in or out.  
*Example:* A deposit of $500 is one cash movement. A payment of $120 is another.

**causation:** when one thing makes another thing happen. Compare *correlation*.  
*Example:* Turning the oven up makes the cake cook faster. The heat causes the change.

**CDN (Content Delivery Network):** a group of computers in many places that keep copies of a website's files, so that each visitor gets them from somewhere nearby.  
*Example:* A video company in Texas uses a CDN. A viewer in Japan gets the video from a computer in Tokyo, so it starts quickly.

**certificate (security):** a digital file that proves a website belongs to who it says it does, and lets the browser set up a private connection to it. It is issued by a trusted organization called a certificate authority.  
*Example:* A browser shows a warning before opening a shop's website, because the site's certificate ran out last week.

**change detection:** the way a web framework notices that some data has changed and updates the screen to match.  
*Example:* A shopper adds an item to the cart. The program notices the change, and the number on the cart icon goes from 2 to 3.

**channel:** the route by which something reaches a business or a customer.  
*Example:* A restaurant takes orders through three channels: its website, the phone and the counter.  
*Other meaning:* More generally, a channel is a passageway that something can travel through, as a wire is a channel for electricity.

**chaos experiment:** one planned test in which part of a system is deliberately made to fail, to see whether the rest keeps working as expected.  
*Example:* A team predicts, "If one of our two servers stops, visitors will not notice." It then switches one off and watches.

**chaos testing:** deliberately causing failures in a system, under control, to find weaknesses before they cause real trouble.  
*Example:* An office cuts its own power for ten minutes on a quiet day to check that the backup generator works.

**characterization test:** a test that records what existing code does now, whether or not that is right, so that anyone who changes the code can tell if its behavior has changed.  
*Example:* Nobody knows why an old program rounds 2.5 down to 2. A test records that it does, before anyone rewrites it.

**CI (Continuous Integration):** a way of working in which programmers combine their changes into the shared version often, and each change is automatically built and tested.  
*Example:* A programmer sends in a small change at 11 a.m. By 11:05, the automatic tests have found a mistake in it.

**CICS (Customer Information Control System):** IBM software for mainframes (large central computers) that handles many short requests from many users at once.  
*Example:* Hundreds of bank tellers look up account balances at the same moment. CICS handles every request.

**CIDR notation:** a short way to write a range of network addresses. The number after the slash says how many of the first bits of the address are fixed, so a bigger number means a smaller range.  
*Example:* `10.0.0.0/24` is a range of 256 addresses. `10.0.0.0/16` is a range of 65,536.

**class:** in object-oriented programming, a description of a type of thing: what information it holds and what it can do. Objects are created from it.  
*Example:* A `Dog` class says that every dog has a name and an age, and can bark. "Rex, age 4" is an object created from it.

**class diagram:** a drawing that shows the types of things in a system, the information each one holds, and how they are related. It is one of the standard diagrams of UML (Unified Modeling Language).  
*Example:* A class diagram for a library shows `Member` and `Book` as boxes, with a line between them labeled "borrows".

**clean code:** code that is easy for another person to read and change. It uses clear names and small parts that each do one thing.  
*Example:* `daysUntilDue` is a clean name. `d2` is not.

**CLI (command-line interface):** a way of using a computer by typing instructions, as opposed to clicking on pictures and buttons.  
*Example:* To see the files in a folder on Linux, a person types `ls` and presses Enter.

**client (computer):** a computer or program that asks another one, called a server, for information or a service.  
*Example:* A web browser is a client. It asks a server for a page, and the server sends it.

**client segment:** a group of clients who have something in common, such as their age or how often they buy.  
*Example:* A gym compares two client segments: people who come before work, and people who come on weekends.

**clone (Git):** to copy a whole project, including its history of changes, from one place to another, usually from a website to your own computer.  
*Example:* A new team member clones the project and has all its files and past versions on their laptop.

**cloud:** computers, storage and software that are owned by a provider and used over the internet, as opposed to being kept in your own building.  
*Example:* A person's phone saves its photos to the cloud. If the phone is lost, the photos are still there.

**CloudFront:** the content delivery network of Amazon Web Services. It keeps copies of a website's files in many places, so they reach each visitor quickly.  
*Example:* A museum in Ohio puts its site on CloudFront. A visitor in Brazil gets the pictures from a computer in South America.

**CloudTrail:** an Amazon Web Services product that records the actions taken in an account: who did what, when, and from where.  
*Example:* A file store has disappeared. CloudTrail shows who deleted it, and at what time.

**CloudWatch:** an Amazon Web Services product that collects measurements and messages from running systems, shows them on charts and sends warnings.  
*Example:* A chart in CloudWatch shows that a server is busiest every day at noon.

**COBOL:** a programming language created around 1960 for business work. Many banks and governments still use programs written in it.  
*Example:* A COBOL program written in the 1980s could still be working out a company's payroll today.

**code review:** reading another person's code before it is added to the shared version, to find mistakes and suggest improvements.  
*Example:* A reviewer writes, "This fails if the list is empty," and the author fixes it.

**code smell:** a sign in the code that something may be badly designed, even though the program works.  
*Example:* The same ten lines are copied into five places. It works, but any fix has to be made five times.

**code-first:** describes creating an API by writing the program first, and then producing the description of the API from it. Compare *contract-first*.  
*Example:* A programmer writes a program that returns library books, and a tool then generates its documentation.

**collection (Postman):** in Postman (a program for sending requests to APIs), a saved group of requests. The requests can be put in order, sorted into folders and shared with other people.  
*Example:* A tester saves ten requests to a weather service in one collection. A teammate opens the collection and can send all ten without typing them again.

**column (database):** one kind of information in a database table, kept for every row. Each column has a name.  
*Example:* In a table of library members, the column `phone` holds each member's phone number.

**column store:** a database that keeps all the values from one column together, instead of keeping each row together. This makes it quick to read a few columns from a very large number of rows.  
*Example:* A chain of stores adds up ten years of sales. The database reads only the "amount" column and skips the customer names and addresses.

**commission:** a fee paid to a broker for carrying out a purchase or sale.  
*Example:* A broker charges a commission of $5 on each trade. Buying $100 of shares costs $105.

**commit:** to save a set of changes in a version control system (software that keeps every version of a set of files), with a short message saying what was changed. The saved change is also called a commit.  
*Example:* A writer fixes two typing errors and commits them with the message "Fix spelling in chapter 3".  
*Other meaning:* In everyday English, to commit is to promise firmly to do something.

**compiler:** a computer program that converts source code (the instructions a programmer writes) into a form that a computer can run. It converts the whole program before any of it runs, as opposed to an interpreter, which converts and runs the instructions one at a time.  
*Example:* A programmer writes a calculator program and runs it through a compiler. The compiler produces a new file, and that file is what the computer runs.

**compliance:** following the laws and rules that apply to a business. Also, the department that makes sure this happens.  
*Example:* A restaurant keeps its refrigerators at the temperature the law requires, and writes the readings down to prove it.

**component (user interface):** a self-contained piece of a screen, with its own appearance and behavior, that can be used in more than one place.  
*Example:* A star-rating control is a component. The same one appears on every product page.  
*Other meaning:* More generally, a component is any one of the parts that make up a whole. A hard drive is a component of a computer.

**composition (UML):** in a class diagram, a "has a" relationship in which the part cannot exist without the whole. Compare *aggregation*.  
*Example:* A house has rooms. If the house is demolished, the rooms are gone too.

**computer program:** a set of instructions that makes a computer perform certain tasks.  
*Example:* A web browser, a calculator app and a game are all computer programs.

**concurrency:** dealing with several tasks during the same period by switching between them. They do not have to run at the same instant. Compare *parallelism*.  
*Example:* One cook makes soup and a salad, stirring the pot between cutting vegetables. Both dishes make progress.

**configuration:** the settings that control how a program or computer works, which can be changed without rewriting the program.  
*Example:* The same program shows prices in dollars for one shop and in euros for another, because the configuration is different.

**Confluence:** a program made by Atlassian in which a team writes and shares documents as linked web pages.  
*Example:* A team keeps its meeting notes in Confluence, where everyone can read and edit them.

**consistency (data quality):** the degree to which copies of the same information agree with each other.  
*Example:* The sales system says a customer lives in Austin, and the billing system says Dallas. The data is not consistent.

**constraint (database):** a rule about what data a database will accept. The database refuses any data that breaks the rule.  
*Example:* A constraint says that `quantity` must be greater than 0. An attempt to save -5 is refused.

**constructor:** in object-oriented programming, a special part of a class that runs when a new object is created, and sets the object's starting values.  
*Example:* Creating `new Dog("Rex", 4)` runs the constructor, which stores the name "Rex" and the age 4.

**consumer group:** in Kafka (software for passing messages between programs), a set of consumers that share the work of reading the same messages. Each message is handled by only one member of the group.  
*Example:* Three copies of a label-printing program form a consumer group. Each order is printed once, by one of the three.

**consumer lag:** how many messages a consumer has not read yet.  
*Example:* 500 orders have arrived and the program has read 480. The lag is 20.

**consumer (messaging):** a program that reads messages which other programs have sent. Compare *producer*.  
*Example:* A shop's website sends a message for each sale. The program that prints packing slips is a consumer of those messages.

**container:** a package that holds a program together with everything it needs to run, kept separate from the other programs on the computer. It runs the same way on different computers.  
*Example:* A program that needs a certain version of Python is put in a container with that version. It then works on any computer that can run containers.

**context diagram:** a simple drawing that shows a whole system as one shape, with the people and other systems it exchanges information with around it.  
*Example:* A context diagram of a cash machine shows one circle for the machine, with "customer" and "bank" outside it and arrows for what passes between them.

**continuous delivery:** a way of working in which every change is automatically built and tested so that it is always ready to release. A person decides when to release it. Compare *continuous deployment*.  
*Example:* A tested version of a website is ready every day. The manager chooses to release it on Thursday.

**continuous deployment:** a way of working in which every change that passes the automatic tests is released to users with no further decision by a person. Compare *continuous delivery*.  
*Example:* A programmer fixes a spelling error at 10 a.m. By 10:15 the correction is on the live website.

**contract (API):** another name for an *API contract*.

**contract test:** a test that checks whether two programs agree on how they exchange information.  
*Example:* A weather service's contract says it returns `temperature` as a number. The test fails when the service sends the word "warm".

**contract-first:** describes creating an API by agreeing on its written description first, and then writing the program to match. Compare *code-first*.  
*Example:* Two teams agree on what a request and a reply will look like. Both can then start work on the same day.

**control (compliance):** something a business does to prevent mistakes and wrongdoing, or to find them.  
*Example:* A shop requires two people to count the cash at closing time.

**control environment:** all the controls that a business has in place, together with how seriously its people take them.  
*Example:* A company requires two signatures on large payments, checks its accounts every day and trains its staff to report errors.

**control (program flow):** the instructions in a program that determine which branch to run.  
*Example:* "If the customer chose delivery, ask for their address. If not, show the restaurant's address."

**controller:** the part of a program that receives each request, passes it to the part that does the work, and sends back the result.  
*Example:* A request comes in to show book 42. The controller asks another part of the program for the book, and then sends the reply.

**Conventional Commits:** an agreed format for the messages that describe saved changes. Each message begins with a word that says what kind of change it is.  
*Example:* `fix: correct the tax on gift cards` and `docs: explain how to install the program`.

**cookie:** a small piece of data that a website stores in a person's browser. The browser sends it back on later visits, so the site can recognize the person.  
*Example:* A shopper adds shoes to a cart and closes the page. A cookie lets the site show the same cart the next day.

**Copilot (GitHub Copilot Chat):** an artificial intelligence assistant made by GitHub that answers questions about code and suggests code. A person has to check what it suggests.  
*Example:* A programmer selects some unfamiliar code and asks, "What does this do?"

**correlation:** when two things tend to change together. It does not prove that one causes the other. Compare *causation*.  
*Example:* Ice cream sales and sunburn both rise in July. Neither causes the other. Hot weather causes both.

**CORS (Cross-Origin Resource Sharing):** a set of rules that lets a server say which other websites may read its data from a browser. Without that permission, the browser blocks them.  
*Example:* A page on `shop.com` asks `prices.com` for data. The browser passes the answer to the page only if `prices.com` has said that `shop.com` is allowed.

**cost basis:** the total amount paid for an investment, including any commission or fees. It is used to work out the profit or loss.  
*Example:* A person buys 10 shares at $20 and pays a $5 commission. The cost basis is $205.

**Cost Explorer:** an Amazon Web Services tool that shows how much an account has spent, and on what.  
*Example:* A chart in Cost Explorer shows that most of last month's bill was for one database.

**CPU:** the part of a computer that carries out the instructions in programs. It stands for "Central Processing Unit".  
*Example:* When a spreadsheet adds up a column, the CPU does the adding.

**CPU core:** one of the separate processing units inside a CPU. Each core can carry out its own instructions, so a CPU with several cores can do several things at the same instant.  
*Example:* On a computer with four cores, one core could play music while another checks for viruses.

**credentials:** the details a person uses to prove who they are when they sign in, such as a user name and password.  
*Example:* Someone finds a password written on a sticky note. The owner's credentials are no longer secret.

**CRUD:** the four basic things that can be done with stored data: create, read, update and delete.  
*Example:* In a contacts app, a person can add a contact, look one up, change a phone number and remove a contact.

**crypto asset:** something of value that exists only as digital records on a blockchain or similar network (a record of transactions that is shared among many computers).  
*Example:* Bitcoin is a crypto asset. There is no coin to hold, only a shared record of who owns how much.

**CSS:** a language that controls how a web page looks, such as its colors, fonts and spacing. It stands for "Cascading Style Sheets".  
*Example:* `h1 { color: blue; }` makes every main heading on the page blue.

**CTE (Common Table Expression):** in SQL (the language used to work with databases), a named step at the start of a query, whose result the rest of the query can use. It is written with the word `WITH`.  
*Example:* The first step finds all overdue books and is named `overdue`. The next step counts the rows in `overdue`.

**curl:** a tool, used by typing commands, that sends a request to a web address and shows the response.  
*Example:* A person types `curl https://example.com` in a terminal. The HTML code of that web page appears in the terminal.  
*Other meaning:* In everyday English, a curl is something with a curved or spiral shape, such as a curl of hair.

**currency:** the money used in a country or group of countries.  
*Example:* The US dollar and the euro are currencies.

**currency pair:** two currencies written together, where the price says how much of the second is needed to buy one unit of the first.  
*Example:* GBP/USD at 1.30 means that one British pound costs $1.30.

**custodian:** a bank or other financial firm that holds investments for safekeeping on behalf of their owners.  
*Example:* An adviser chooses the investments, but the client's shares are held by a separate custodian.

**cut-off:** the latest time at which something can arrive and still be handled in the current round of work.  
*Example:* A post office's cut-off is 5 p.m. A letter handed in at 5:10 goes out the next day.

**cyclomatic complexity:** a count of the number of separate paths through a piece of code. The higher the number, the harder the code is to understand and test.  
*Example:* A function with no decisions in it has a complexity of 1. Adding one "if" makes it 2.

## D

**daemon:** a program that runs in the background without a person controlling it, usually waiting to do some task when it is needed.  
*Example:* A printing daemon waits all day. When someone prints a page, it sends the page to the printer.

**dashboard:** one screen that shows the most important numbers and charts about something.  
*Example:* A delivery company's dashboard shows how many parcels are on the road, how many are late and how many vans are in use.

**data dictionary:** a document that explains every piece of data a system stores: what it means, what values are allowed and where it comes from.  
*Example:* "`due_date`: the day a book must be returned. It is always 21 days after the loan date."

**data feed:** a regular or continuous supply of data from one system to another.  
*Example:* A sports website receives a data feed of live scores.  
*Other meaning:* A news feed is a flow of individual items, such as stories or posts, that a person reads as they arrive.

**data flow diagram (DFD):** a drawing that shows where information comes from, what is done with it, where it is stored and where it goes.  
*Example:* For a library, it shows a reader sending a loan request, a process called "Lend book", and a store called "Loans".

**data interchange format:** an agreed way of writing data down, so that one program can send it and another can read it. The two programs can be written in different languages. JSON and XML are examples.  
*Example:* A weather service sends its forecast as JSON. A phone app and a website both read it, although each is written in a different language.

**data quality dimensions:** the different ways in which data can be good or bad. Common ones are completeness, uniqueness, validity, accuracy, consistency and timeliness.  
*Example:* In a customer list, a missing phone number is a completeness problem. The same customer listed twice is a uniqueness problem.

**data structure:** a way of organizing related pieces of data so that they are easy to use. Different structures suit different jobs.  
*Example:* A list keeps items in order. A dictionary lets you look up an item by its name.

**data type:** what kind of information a piece of data is, such as a whole number, text, or true or false. It determines what can be done with the data.  
*Example:* The number 5 can be multiplied by 2. The word "five" cannot.

**data warehouse:** a large database that gathers data from several sources and keeps it for reporting and study.  
*Example:* A chain of stores sends every branch's sales to one data warehouse, where the managers compare five years of results.

**database:** an organized collection of related information, kept on a computer so that people and programs can search it, add to it and change it.  
*Example:* A library keeps its members, books and loans in a database, so a librarian can quickly find out who has a book.

**dataset (mainframe):** on a mainframe (a large central computer), the name for a file.  
*Example:* A dataset named `PAYROLL.MASTER` holds one record for each employee.  
*Other meaning:* More generally, a data set is any collection of related data, such as the grades of one class of students.

**dead-letter topic:** a place where messages that could not be processed are put, so that they are not lost and do not hold up the rest.  
*Example:* A message arrives with no address in it. The program moves it to the dead-letter topic for a person to look at, and carries on with the next.

**dealing desk:** the people in a financial firm who carry out trades for clients.  
*Example:* A client phones the dealing desk and asks it to buy 100 shares.

**debugger:** a tool that lets a programmer run a program one step at a time and look at its data, to find out why it is not working properly.  
*Example:* The programmer steps through the code line by line and sees that `total` becomes 0 when it should be 45.

**decimal (data type):** a type of data for numbers with a fractional part that must be stored exactly, such as amounts of money.  
*Example:* Storing $19.99 as a decimal keeps it at exactly 19.99, where some other number types would store a very close value.  
*Other meaning:* In mathematics, "decimal" describes the number system based on ten, which uses the digits 0 to 9.

**decision log:** a running list of a team's important decisions, with the date and the reason for each.  
*Example:* "May 4: we will not support printing in the first version, because only 2% of users asked for it."

**decorator:** in TypeScript, a label starting with `@` that is placed above a class or function to give a framework information about it.  
*Example:* `@Component` above a class tells Angular that the class describes part of a screen.

**defect:** a difference between what a product does and what it is supposed to do.  
*Example:* A form should accept names of up to 50 letters, but it stops at 20.

**defect log:** the list of defects found in a product, with how serious each one is and what is being done about it.  
*Example:* "Number 12: the total is wrong when a coupon is used. Serious. Being fixed by Ana."

**Definition of Done (DoD):** a team's agreed list of what must be true before any piece of work counts as finished.  
*Example:* "The code has been reviewed, the tests pass and the help page is updated."

**Definition of Ready (DoR):** a team's agreed list of what must be true before work on an item can begin.  
*Example:* "We know who needs it and why, and everyone agrees on how it will be tested."

**denormalization:** deliberately storing the same information in more than one place in a database, to make reading faster. The copies then have to be kept in step. Compare *normalization*.  
*Example:* Each order also stores the customer's name, so a list of orders can be shown without looking up every customer.

**dependency:** something that a program needs in order to work, usually code written by someone else.  
*Example:* A photo app uses another company's code to read image files. That code is a dependency.

**dependency injection (DI):** a way of writing programs in which a part of the program is handed the other parts it needs, as opposed to creating them itself. This makes it easy to swap one for another.  
*Example:* A report program is given a printer to use. In a test, it is given a pretend printer, and the report program does not have to change.  
*Other meaning:* In computer security, "injection" is a kind of attack.

**dependency map:** a drawing that shows what depends on what, used to see what else a change could affect.  
*Example:* The map shows that the website, the phone app and the monthly report all use the customer database.

**dependency scanning:** automatically checking the outside code that a program uses against a list of known security problems.  
*Example:* A scan reports that version 2.1 of an image library has a known weakness, and that version 2.2 fixes it.

**deployment:** putting a program in place and making sure it is running, so that people can use it.  
*Example:* A new version of a website is finished on Monday and deployed on Tuesday, when visitors first see it.

**deployment readiness:** whether everything is in place to release a program safely, including the program itself, the people involved and a plan for going back if something goes wrong.  
*Example:* Before the release, the team checks that the tests pass, the support staff are trained and the old version can be restored.

**deposit:** money put into an account.  
*Example:* A person moves $500 from their bank into their brokerage account. That is a deposit of $500.

**design thinking:** a method for solving problems that starts with the people who have the problem. Its stages are: understand the users, define the problem, think up ideas, build a rough version and test it. Stages are often repeated.  
*Example:* A team watches people struggle with a ticket machine, sketches five new designs, and tries a cardboard version with real passengers.

**detective control:** a check that finds an error or wrongdoing after it has happened. Compare *preventive control*.  
*Example:* A shop counts its stock each month and finds that three items are missing.

**development (dev):** the environment (the computers and settings) where programmers build and try out changes. Real users do not see it.  
*Example:* A programmer tries a new page layout in development. The public website does not change.

**DevSecOps:** building security checks into every step of creating and running software, as opposed to checking once at the end. It is short for "development, security and operations".  
*Example:* Every time a programmer saves a change, a tool automatically looks for security weaknesses.

**DevTools:** the tools built into a web browser that let a programmer inspect a page and find problems in it.  
*Example:* A programmer opens DevTools and sees that a picture is missing because its address is misspelled.

**dictionary (data structure):** a collection of data in which each item is stored under a unique name, called a key, and is looked up by that key. Some languages call it a *map*.  
*Example:* A dictionary of phone extensions could hold "Ana": 101 and "Ben": 102. Looking up "Ben" gives 102.

**diff:** a display of the differences between two versions of a file, showing what was added and what was removed.  
*Example:* A diff shows the line "Bake for 20 minutes" removed and "Bake for 25 minutes" added.

**directory:** another name for a folder: a named place on a computer that holds files and other folders.  
*Example:* A directory named `recipes` could hold the files `soup.txt` and `bread.txt`.

**distributed team:** a team whose members work in different places.  
*Example:* A team has two people in Boston, one in Dublin and three in Bangalore.

**distribution (Linux):** a complete, ready-to-install version of the Linux operating system, put together by one organization. "Distro" is the short form.  
*Example:* Ubuntu and Red Hat Enterprise Linux are two distributions.  
*Other meaning:* In statistics, a distribution describes how often each possible result occurs.

**DNS:** the system that converts the names of websites into the numeric addresses that computers use to find each other. It stands for "Domain Name System".  
*Example:* A person types `example.com`. DNS finds the matching numeric address, and the browser connects to it.

**Docker:** a program for creating and running containers (packages that hold a program and everything it needs to run).  
*Example:* A programmer uses Docker to run a database on a laptop without installing the database itself.

**Dockerfile:** a text file of instructions that tells Docker how to build a container image, step by step.  
*Example:* A Dockerfile says: start with Python, copy in these files, and run `app.py`.

**document database:** a database that stores each record as one document, usually written in a format such as JSON, instead of as rows in linked tables. Two documents do not need to have the same fields.  
*Example:* A library keeps one document for each member. It holds the member's name and a list of every book they have borrowed.

**domain (business):** the area of activity that a system is about, with its own words and rules.  
*Example:* The domain of a hospital system includes patients, appointments and prescriptions.  
*Other meaning:* On the internet, a domain is a name that identifies a website, such as `example.com`.

**domain engine:** the part of a program that contains the rules of the business, kept separate from the screens and the database.  
*Example:* In a library system, the domain engine decides whether a member may borrow another book.

**domain model:** a description of the important things in a business, what is known about each one, and how they are related.  
*Example:* A library's domain model says that members borrow copies, and that each copy is of one book.

**domain name:** the name that identifies a website, used in place of its numeric address.  
*Example:* In `https://www.example.com/news`, the domain name is `example.com`.

**downstream:** describes a system that receives data from another one, or depends on it. Compare *upstream*.  
*Example:* A weather station sends its readings to a news website. The website is downstream of the station.

**DRY (Don't Repeat Yourself):** the principle that each rule or piece of logic should be written in only one place in a program, so that a change has to be made only once.  
*Example:* The tax rate is stored once and used by ten pages. When it changes, one edit updates them all.

**DTO (Data Transfer Object):** a simple object used only to carry data from one part of a system to another. It holds values and does no work of its own.  
*Example:* A sign-up form's name and email address are put into one object and sent to the program that creates the account.

## E

**EC2:** an Amazon Web Services product that rents out virtual computers by the hour or second. It stands for "Elastic Compute Cloud".  
*Example:* A company rents ten extra computers on EC2 for its holiday sale and gives them up the week after.

**ECR (Elastic Container Registry):** an Amazon Web Services product that stores container images, so that other computers can download and run them.  
*Example:* A team puts version 12 of its program in ECR. Three servers then download it from there.

**ECS (Elastic Container Service):** an Amazon Web Services product that runs containers and keeps the chosen number of them running.  
*Example:* A team asks for three copies of its program. When one stops, ECS starts another.

**EDA (Exploratory Data Analysis):** looking through a set of data to learn what is in it, before drawing conclusions or building anything from it.  
*Example:* Before studying a year of bike rentals, an analyst checks how many there were each month and whether any dates are missing.

**effective-dated history:** a way of keeping records in which old values are kept, each with the dates when it applied, and are not overwritten.  
*Example:* An address record shows "12 Oak St, 2019 to 2023" and "8 Elm St, from 2023".

**elicitation:** drawing out what people need by asking questions, watching them work and checking what they meant, as opposed to just writing down what they ask for.  
*Example:* A customer asks for a bigger button. Questions reveal that the real trouble is finding the button at all.

**encapsulation:** in object-oriented programming, keeping an object's data and the code that works on it together, so that other parts of the program can use the data only in approved ways.  
*Example:* A `BankAccount` object does not let other code change its balance directly. Other code has to use `deposit` or `withdraw`.

**encryption:** changing information into a form that cannot be understood without a key, which can change it back. Compare *hashing*.  
*Example:* A message is encrypted before it is sent. Anyone who intercepts it sees nonsense, but the person with the key can read it.

**endpoint:** one address in an API that a program can send requests to, together with the kind of request it accepts.  
*Example:* `GET /books/42` is an endpoint that returns the details of book 42.

**end-to-end test (e2e):** a test that uses a whole system the way a person would, from start to finish.  
*Example:* A test opens a shop's website, adds a book to the cart, pays, and checks that a confirmation appears.

**entity:** a thing that a business needs to keep information about.  
*Example:* For a library, the entities could be Member, Book and Loan.

**entrance (program):** the point where a program, or one part of it, starts.  
*Example:* A recipe's entrance is step 1.

**entry and exit criteria:** the conditions that must be met before a stage of work can start (entry), and before it counts as finished (exit).  
*Example:* Entry: "All test accounts have been set up." Exit: "Every test has been run, and no serious problems are left."

**envelope (event):** the standard information wrapped around every message in a system, such as an ID number, a type and a time. The message's own content is called the *payload*.  
*Example:* Like a paper envelope, it says what the message is and when it was sent, whatever is inside.

**environment (deployment):** one complete setup of computers and settings in which a program runs for a particular purpose.  
*Example:* A team tries out changes in a test environment. Customers use the production environment.

**environment (Postman):** in Postman (a program for sending requests to APIs), a named set of values that can be swapped all at once.  
*Example:* A tester switches from the "test" environment to the "live" one, and every request goes to the live address.

**environment variable:** a named value that is set outside a program, in the operating system, and that programs can read.  
*Example:* The variable `LANG` can tell programs which language to show their messages in.

**epic:** a large piece of work that is broken down into smaller ones, called user stories.  
*Example:* "Online returns" is an epic. "Print a return label" and "Track my refund" are two of its stories.

**equity:** ownership in a company, usually in the form of shares. "Equities" is another word for stocks.  
*Example:* A person who owns 10 of a company's 1,000 shares holds 1% of its equity.

**equivalence partitioning:** dividing the possible inputs into groups that should all be treated the same way, and testing one from each group.  
*Example:* A form accepts ages 18 to 65. The groups are "under 18", "18 to 65" and "over 65", so the tester tries 10, 40 and 80.

**ER diagram (entity relationship diagram):** a drawing that shows the things a database stores information about, and how they are related.  
*Example:* An ER diagram for a library shows a box for Member and a box for Loan, joined by a line that means "one member can have many loans".

**error code:** a short number or word that identifies exactly what went wrong.  
*Example:* A printer shows `E04`. The manual says that E04 means the paper is jammed.

**error shape:** the agreed layout that every error message from an API follows, so that other programs can read any of them the same way.  
*Example:* Every error has a `code`, a `message` and a `time`, whatever went wrong.

**ETF:** a fund whose shares are bought and sold on a stock exchange throughout the day, like the shares of a company. It pools many investors' money to buy a collection of investments. It stands for "exchange-traded fund".  
*Example:* One share of an ETF could give its owner a small part of 500 different companies.

**ETL (Extract, Transform, Load):** a process that takes data from one place, cleans or changes it, and puts it in another place.  
*Example:* Each night, sales are taken from every store's system, all prices are changed to dollars, and the result is saved in one database.

**event:** a record that something happened, sent out so that other programs can react to it.  
*Example:* "Parcel 118 was delivered at 14:05." One program emails the customer, and another updates the delivery map.  
*Other meaning:* On a web page, an event is something that happens to a part of the page, such as a click.

**event-driven architecture:** a design in which the parts of a system communicate by announcing that things have happened, as opposed to giving each other direct instructions.  
*Example:* A shop's website announces "order placed". The warehouse and the billing system each react, and the website does not need to know about either one.

**exception:** a problem that comes up while a program is running and interrupts its normal steps. The program can be written to notice the problem and respond to it.  
*Example:* A program is downloading a photo when the internet connection drops. This causes an exception, and the program shows a "Try again" button instead of stopping.  
*Other meaning:* In everyday English, an exception is a person or thing that does not follow the usual rule.

**exception handling:** writing code that says what a program should do when something goes wrong while it is running.  
*Example:* A program tries to open a file. If the file is missing, it shows a message and keeps running.

**exchange:** an organized market where investments are bought and sold.  
*Example:* The New York Stock Exchange is an exchange where people trade the shares of many companies.

**exchange rate:** the price of one currency in terms of another.  
*Example:* If the exchange rate is 1.10 dollars to the euro, 100 euros can be changed for 110 dollars.

**execute (permission):** on Linux, permission to run a file as a program.  
*Example:* A file named `backup.sh` can be read, but it will not run until its owner gives it execute permission.

**Executed (milestone):** the point in an order's life when the purchase or sale actually takes place, at a definite price.  
*Example:* An order to buy 5 shares has been waiting. At 10:15 a seller is matched and the shares are bought at $20.

**executed price:** the price at which an order was actually filled. It can differ from the price shown when the order was placed.  
*Example:* The screen showed $20.00, but the price moved, and the order was filled at $20.02. The executed price is $20.02.

**execution environment:** everything on a computer that a program needs around it while it is running, such as memory, settings and supporting programs.  
*Example:* JavaScript code can run in a browser or in Node.js. Those are two different execution environments.

**execution role:** in Amazon Web Services, the set of permissions used to start a container, for example to download it and to write its messages to a log.  
*Example:* A container will not start, because its execution role does not have permission to download the image.

**execution (trading):** carrying out an order by actually buying or selling at a definite price.  
*Example:* A client sends an order at 9:59. Execution happens at 10:00, when the shares are bought at $20.

**exit (program):** the point where a program, or one part of it, finishes and stops.  
*Example:* A program prints a receipt and then exits.

**EXPIRED:** the order status that means the order was never filled and its time ran out, so it is no longer active.  
*Example:* An order to buy at $50 is good for one day. The price never drops that low, so at the close of the market the order becomes EXPIRED.

**exploratory testing:** testing without a written script, where the tester learns about the product and decides what to try next while using it.  
*Example:* A tester wonders what happens if they click "Pay" twice very quickly, and tries it.

## F

**failed settlement:** when the money or the investment is not handed over on the date it was due.  
*Example:* A person buys 10 shares, but on the settlement date the seller does not deliver them.

**Fargate:** an Amazon Web Services product that runs containers without the customer having to set up or look after the computers underneath.  
*Example:* A team says, "Run this container with this much memory." Fargate finds the computer for it.

**feature branch:** a separate copy of a project's files, made to work on one new feature, and combined back into the main version when the feature is finished.  
*Example:* A programmer creates the branch `add-search-box`, builds the search box there, and then merges it.

**fee:** money charged for a service.  
*Example:* A broker charges $5 for each trade.

**fetch:** in JavaScript, a built-in function that asks a server for data over the internet.  
*Example:* `fetch("/weather")` asks the server for the weather without reloading the page.

**field:** one piece of information in a record or a form, with its own name.  
*Example:* A contact record could have the fields "name", "phone" and "email".

**field (mainframe):** on a mainframe, a set number of characters in a fixed place in each line of a file, holding one piece of information.  
*Example:* In every line of a payroll file, characters 1 to 6 are the employee number and characters 7 to 30 are the name.

**Figma:** a program that runs in a web browser and is used to design screens and share the designs with other people.  
*Example:* A designer draws a sign-in screen in Figma, and a teammate adds a comment to it.

**file system:** the way an operating system organizes files and folders on a disk, so that they can be stored and found again.  
*Example:* On Windows, a file system could show the folder `Documents` with `letter.docx` inside it.

**fill:** the completion of an order: the purchase or sale takes place at a definite price.  
*Example:* A person orders 10 shares at 10:00. At 10:01 they get a fill at $20.05.

**FILLED:** the order status that means the whole order has been carried out.  
*Example:* An order to buy 10 shares becomes FILLED when all 10 have been bought.

**FINRA:** the Financial Industry Regulatory Authority, a private, not-for-profit organization that oversees brokerage firms in the US. It writes rules, checks that firms follow them and can punish those that do not. The *SEC* supervises it.  
*Example:* A broker makes trades that a client never agreed to. FINRA can investigate and fine the broker.

**firm commitment:** an agreement that has been recorded and that both sides are bound by, whatever happens next.  
*Example:* Once a hotel confirms a booking in writing, it must hold the room.

**first failure wins:** a rule for checking a request: the checks are done in a fixed order, and only the first one that fails is reported.  
*Example:* A form has a missing name and a bad date. The name is checked first, so the person is told only about the name.

**fixture (software):** a ready-made stand-in, such as sample data, that a team uses while the real thing isn't ready.  
*Example:* A team is building a library website. Until they have the real list of members, they use a file of ten made-up members.

**flag (command line):** an extra word or letter added to a typed command to change what it does. It usually starts with a hyphen. It is also called an *option*.  
*Example:* `ls` lists files. `ls -l` lists them with more detail, because of the flag `-l`.

**flowchart:** a drawing that shows the steps of a process as shapes joined by arrows, including the points where a decision is made.  
*Example:* A diamond that says "Is it raining?" has two arrows. "Yes" goes to "Take an umbrella" and "No" goes to "Go outside".

**foreign exchange (FX):** swapping one country's money for another's.  
*Example:* A traveler swaps $100 for euros before a trip to Spain.

**foreign key:** a column in one database table that holds the primary key (the unique identifier) of a row in another table. It links the two rows.  
*Example:* Each row in a `Loans` table has a `member_id`, which points to one row in the `Members` table.

**framework:** a ready-made set of code that a program is built on. It provides the overall structure, and the programmer fills in the parts that are particular to their program.  
*Example:* A web framework already knows how to receive requests and send back pages. The programmer writes only what each page should show.

**front end:** the parts of a website or program that a user sees and interacts with. Compare *back end*.  
*Example:* The search box, pictures and buttons on a shop's website are its front end.

**function:** a named set of instructions that performs one task, and can be used again and again from different places in a program.  
*Example:* `calculateTip(50)` works out the tip on a $50 bill. Another part of the program can use it for a $20 bill.  
*Other meaning:* In mathematics, a function is a rule that gives one result for each value put into it.

**functional requirement:** a statement of something a system must do. Compare *non-functional requirement*.  
*Example:* "A member can renew a book online."

**fund:** a pool of money collected from many investors and invested together on their behalf.  
*Example:* A thousand people each put in $500. The fund uses the $500,000 to buy shares in fifty companies.

## G

**gate (process):** a point in a process where the work cannot continue until a condition is met.  
*Example:* Before a plane can take off, a checklist must be completed and signed.  
*Other meaning:* In electronics, a logic gate is a tiny circuit that takes one or more on/off signals and gives one on/off result.

**Gherkin:** a plain-text format for writing examples of how a system should behave, using the words Given, When and Then. People can read it, and tools can use it to run tests.  
*Example:* "Given the store is closed, When a customer places an order, Then the order is sent the next morning."

**Git:** a program that keeps every version of a set of files and lets several people work on them at the same time. It is the most widely used version control system.  
*Example:* A programmer breaks something on Friday and uses Git to go back to Thursday's version.

**Gitflow:** a way of using branches in which finished work is collected on one long-lasting branch and released from another. It suits products released in planned versions.  
*Example:* Work for version 3 is gathered on a branch named `develop`, while customers still get version 2 from `main`.

**GitHub:** a website, owned by Microsoft, where people store projects that use Git, review each other's changes and keep track of tasks.  
*Example:* A programmer puts a project on GitHub, and another of the team's programmers across the country suggests a fix.

**GitHub Actions:** a part of GitHub that runs tasks automatically when something happens in a project.  
*Example:* Each time someone sends in a change, GitHub Actions runs the tests.

**GitHub flow:** a simple way of using branches: create a branch, make changes, ask for a review, and combine the branch into the main version, which is always ready to release.  
*Example:* A writer makes the branch `fix-chapter-2`, a colleague approves it, and it is merged that afternoon.

**GitHub Pages:** a part of GitHub that puts a project's web pages on the internet, free of charge for public projects.  
*Example:* A student publishes a page about birds at an address ending in `github.io`.

**.gitignore:** a text file that lists the files and folders Git should leave out.  
*Example:* A line that says `*.log` tells Git to ignore every file whose name ends in `.log`.

**Given, When, Then:** a three-part pattern for writing an example that can be tested. Given: the starting situation. When: the one thing that happens. Then: the result that should follow.  
*Example:* "Given a cart with two books, When the shopper removes one, Then the cart shows one book."

**go/no-go recommendation:** advice, based on evidence, on whether something is ready to go ahead.  
*Example:* "Go: every test passed. The one known problem affects only the color of a button."

**graphical user interface (GUI):** a way of using a computer through windows, pictures, buttons and menus, as opposed to typing commands.  
*Example:* A person drags a file to the trash can on the screen.

**group (Linux):** a named set of user accounts that can be given the same permissions all at once.  
*Example:* Everyone in the group `editors` can change the files in the folder `articles`.

**GuardDuty:** an Amazon Web Services product that watches an account for signs of an attack and sends a warning.  
*Example:* GuardDuty warns that someone is signing in from a country where the company has no staff.

**guardrail measure:** a number a team watches to make sure that improving one thing doesn't make something else worse.  
*Example:* A call center wants shorter calls. Its guardrail measure is how many people have to call back a second time.

## H

**handoff (process):** a point where work passes from one person, team or system to another.  
*Example:* A nurse going off duty tells the next nurse how each patient is doing.

**happy path:** the way a process goes when everything works and nothing unusual happens.  
*Example:* A shopper picks an item, pays, and gets a receipt. There is no declined card and nothing is out of stock.

**hashing:** turning data into a short, fixed-length value that cannot be turned back into the original. The same data always gives the same value. Compare *encryption*.  
*Example:* A site stores the hash of a password. At sign-in it hashes what the person typed and compares the two, so it never needs to store the password.

**HAVING:** in SQL (the language used to work with databases), the word that keeps only the groups that meet a condition, after rows have been grouped together.  
*Example:* `GROUP BY city HAVING COUNT(*) > 100` shows only the cities with more than 100 customers.

**header (HTTP):** a named piece of information sent along with a web request or response that describes it, separate from the main content.  
*Example:* `Content-Type: text/html` tells the browser that what follows is a web page.

**health check:** a small, regular test of whether a program is running and able to do its work.  
*Example:* Every 30 seconds, a tool asks each copy of a program, "Are you OK?" A copy that does not answer gets no more visitors.

**history (Git):** the full list of saved changes in a project, with who made each one, when, and why.  
*Example:* A programmer looks through the history to find out when a line was changed.

**holding:** the amount of one investment that a person owns.  
*Example:* A person who bought 10 shares of a company and sold 4 has a holding of 6 shares.

**home directory:** the folder on a computer that belongs to one user, where that person's own files are kept.  
*Example:* On Linux, the home directory of a user named Ana is usually `/home/ana`.

**host (network):** any computer or other device that is connected to a network and exchanges data with other devices on it.  
*Example:* On a home network, a laptop, a phone and a printer are all hosts.  
*Other meaning:* For websites, a host is a company that keeps other people's websites on its servers.

**HTML:** the language used to write web pages. It marks each part of the page as a heading, a paragraph, a link, a picture and so on. It stands for "HyperText Markup Language".  
*Example:* `<h1>Soup of the day</h1>` is a main heading.

**HTTP:** the set of rules that web browsers and web servers follow to ask for and send information. It stands for "Hypertext Transfer Protocol".  
*Example:* A person clicks a link. The browser sends an HTTP request for the page, and the server sends the page back.

**HTTP method:** the word in a web request that says what the sender wants to do. `GET` asks for something, `POST` sends something new, `PUT` replaces something and `DELETE` removes something.  
*Example:* `DELETE /photos/7` asks the server to remove photo 7.

**HttpClient (Angular):** the part of the Angular framework that sends requests to a server and receives the answers.  
*Example:* A page uses `HttpClient` to get the list of today's flights.

**HTTPS:** HTTP with encryption, so that nobody in between can read or change what is sent.  
*Example:* A browser shows an address that starts with `https://` when a person signs in to their bank.

## I

**IaaS:** a kind of cloud service in which the provider rents out the basic equipment, such as computers, storage and networks, and the customer installs and runs everything on top. It stands for "Infrastructure as a Service". Compare *PaaS* and *SaaS*.  
*Example:* It is like renting an empty kitchen. The cook brings the food, the pans and the recipes.

**IaC (Infrastructure as Code):** describing the computers and networks you want in a text file, and having a tool create them from it, as opposed to setting them up by hand.  
*Example:* A file says "two servers and one database". Running the tool creates all three, the same way every time.

**IAM (Identity and Access Management):** controlling who can use a system and what each of them may do. It is also the name of the Amazon Web Services product that does this.  
*Example:* A new employee is given an account that can read reports, but cannot change them.

**IDE (Integrated Development Environment):** a program for writing software that brings several tools together, such as a code editor, a way to run the code and a tool for finding errors.  
*Example:* A programmer writes code, runs it and finds a mistake in it, all in the same window.

**ideation:** coming up with many ideas before judging any of them.  
*Example:* A team spends ten minutes writing down every way it can think of to shorten a line of customers, and only then discusses them.

**idempotency key:** a unique value sent with a request so that, if the same request arrives twice, the system acts on it only once.  
*Example:* A shopper's connection drops and the browser sends the payment again. Both requests carry the same key, so the card is charged once.

**idempotent:** describes an action that has the same result whether it is done once or many times.  
*Example:* Pressing an elevator's call button five times has the same result as pressing it once.

**identity provider (IdP):** a service that checks who a person is, and then confirms it to other websites and programs, so that they do not each need their own password for that person.  
*Example:* A person signs in to a recipe website using their email account. The email company checks their password and tells the recipe website who they are. The email company is the identity provider.

**image (container):** the saved package from which containers are started. It holds a program and everything it needs. One image can be used to start many containers.  
*Example:* A team makes one image of its program and starts three containers from it.

**impact analysis:** working out what else a change would affect before making it.  
*Example:* Before changing the format of its product codes, a shop finds that the website, the price labels and the stock report all use them.

**increment (Scrum):** the finished, usable piece of work that a team adds to its product in one sprint (a short, fixed period of work).  
*Example:* After two weeks, a shop's website can also show customer reviews. That is the increment.  
*Other meaning:* In mathematics, an increment is the fixed amount added each time. Counting by fours has an increment of four.

**index (array):** a number that says where an item is in an array. In many languages, the first item has the index 0.  
*Example:* In the array "red", "green", "blue", the index of "green" is 1.

**index (database):** an extra structure that a database keeps so that it can find rows quickly. It makes reading faster and adding data slightly slower.  
*Example:* Like the index of a book, it leads straight to the right place, so the database does not have to read every row.

**indicative price:** a price shown as a guide before an order is placed. The actual price may be different.  
*Example:* A screen shows $20.00 when a person starts an order. By the time it is filled, the price is $20.02.

**inheritance:** in object-oriented programming, basing a new class on an existing one, so that it gets everything the existing one has and can add more.  
*Example:* A `Dog` class is based on an `Animal` class. It already has a name and an age, and it adds "bark".

**injection (security):** an attack in which someone types instructions into a place meant for ordinary data, and the system carries them out.  
*Example:* In a search box, an attacker types a database command. A badly written site runs it and shows private data.

**instance:** one actual example of something that a program has defined. In object-oriented programming, it is an object created from a class.  
*Example:* `Dog` is a class. Rex and Bella, each created from it, are two instances.

**instance profile:** in Amazon Web Services, the way a rented virtual computer is given permissions, so that no password or key has to be stored on it.  
*Example:* A server is allowed to read files from one storage bucket because of its instance profile.

**instruction:** a command that tells a computer to perform one operation.  
*Example:* "Add these two numbers" is an instruction.

**instruction counter:** the place in a processor that holds the location of the next instruction to carry out. It is also called a "program counter" or "instruction address register".  
*Example:* While the computer carries out instruction 5, the counter points to instruction 6.

**instrument:** in finance, something that can be bought and sold as an investment, such as a share, a bond or a pair of currencies.  
*Example:* A trading screen lists three instruments: one company's shares, a government bond and EUR/USD.

**integer:** a whole number, with no fractional part. It can be positive, negative or zero.  
*Example:* -3, 0 and 42 are integers. 2.5 is not.

**integration test:** a test that checks whether separate parts of a system work together.  
*Example:* One part saves an order and another prints it. The test saves an order and checks that the right one is printed.

**interface:** the place where two things meet and communicate, such as a person and a computer, or two programs.  
*Example:* The buttons and screen of a cash machine are its interface with the customer.

**interface (Java):** a list of the methods (actions) that a class must provide, without saying how they work. Any class that provides them can be used in the same way.  
*Example:* A `Playable` interface requires `play()` and `stop()`. A `Song` class and a `Video` class each do them in their own way.

**internet:** a worldwide network of connected computer networks that can pass data to one another.  
*Example:* A person in Canada reads a page stored on a computer in Australia.

**internet service provider (ISP):** a company that connects homes and businesses to the internet.  
*Example:* A family pays an ISP each month for the internet connection in their home.

**interpreter:** a program that reads a program's instructions and carries them out one at a time, as opposed to a compiler, which converts them all before any of them run.  
*Example:* A Python interpreter reads line 1 and does it, then reads line 2 and does it.

**invalidation (CloudFront):** telling a content delivery network to throw away its stored copies of a file, so that visitors get the new version.  
*Example:* A shop changes its logo. Until it does an invalidation, some visitors still see the old one.

**inversion of control:** a design in which a framework decides when to run a programmer's code, as opposed to the programmer's code being in charge of the framework.  
*Example:* The programmer writes a function named `showPage`. The framework calls it each time a visitor arrives.

**INVEST (user stories):** a checklist for a good user story (a short description of something a user needs). The story should be Independent, Negotiable, Valuable, Estimable, Small and Testable.  
*Example:* "Make the site better" fails the checklist. It is not small, and nobody could test it.

**invest:** to put money into something in the hope that it will grow in value or bring in income.  
*Example:* A person buys shares in a company and hopes they will be worth more in ten years.

**investment lifecycle:** the stages that an investment order goes through, from being placed to the money and the investment changing hands.  
*Example:* An order is placed, checked, accepted, carried out, recorded and finally settled.

**IP address:** the number that identifies a device on a network, so that data can be sent to it.  
*Example:* `192.168.1.20` could be the IP address of a printer in an office.

**issue (Jira):** one item of work recorded in Jira, such as a task, a problem or a request.  
*Example:* "The search box does not work on phones" is an issue. It has a description, a status and a person working on it.

**issue key (Jira):** the short code that identifies one issue in Jira. It is made of letters for the project and a number.  
*Example:* `SHOP-42` is issue number 42 in the project named SHOP.

## J

**Java:** a programming language, released in 1995, that can run on most kinds of computer.  
*Example:* The same Java program can run on a Windows laptop and a Linux server.

**Java Virtual Machine (JVM):** the program that runs Java programs. It converts Java bytecode (the code the Java compiler produces) into instructions for the specific computer it is on.  
*Example:* A programmer compiles a Java program once. The JVM on each computer then runs it.

**JavaScript:** a programming language used mainly to make web pages respond to the people using them. In spite of its name, it is not related to Java.  
*Example:* A menu opens when a visitor clicks on it, because of some JavaScript in the page.

**JCL (Job Control Language):** a language used on mainframes (large central computers) to say which programs to run, in what order, and which files they should use.  
*Example:* A set of JCL instructions says: sort the sales file, then run the report program on the result.

**JDK (Java Development Kit):** the set of tools needed to create Java programs. It includes the compiler and everything needed to run the result.  
*Example:* A programmer installs the JDK on a new laptop before writing any Java.

**Jenkins:** a program that automatically builds, tests and releases software whenever it is changed.  
*Example:* A programmer saves a change, and Jenkins runs 200 tests on it.

**Jenkinsfile:** a text file, kept with a project, that tells Jenkins which steps to perform.  
*Example:* A Jenkinsfile lists three stages: Build, Test and Deploy.

**Jira:** a program made by Atlassian that teams use to keep track of their tasks and problems.  
*Example:* A team lists everything it has to do in Jira and marks each item when it is finished.

**join (SQL):** in SQL (the language used to work with databases), a way to get information from two or more tables at once, by matching rows that share a value.  
*Example:* The `Loans` table holds only member numbers. Joining it to the `Members` table shows the name of the person who has each book.

**journey map:** a drawing of a person's whole experience of reaching a goal, step by step, including what they do and how they feel.  
*Example:* For a trip to the doctor, it shows booking online (easy), waiting (bored) and paying (confused).

**JPA/Hibernate:** tools that let a Java program save and load objects in a database without the programmer writing most of the database commands. JPA is the standard, and Hibernate is a widely used product that follows it.  
*Example:* A program asks to save a `Book` object, and Hibernate writes the command that stores it.

**JQL (Jira Query Language):** the language used to search for items in Jira.  
*Example:* `status = "In Progress" AND assignee = ana` finds everything that Ana is working on now.

**JRE (Java Runtime Environment):** the software needed to run Java programs, but not to create them. Compare *JDK*.  
*Example:* A person who only wants to play a game written in Java needs a JRE.

**JSON (JavaScript Object Notation):** a text format for exchanging data between programs. It is easy for both people and computers to read.  
*Example:* `{"title": "Soup", "minutes": 20}`

**JUnit:** a tool for writing and running automatic tests of Java code.  
*Example:* A JUnit test checks that `add(2, 3)` gives 5, and reports a failure if it does not.

**JWT (JSON Web Token):** a small piece of signed data that states facts about a user. A program can check the signature to be sure that the facts have not been changed.  
*Example:* A JWT says "user 17, may read reports, valid until 3 p.m." If anyone changes the 17 to 18, the signature no longer matches.

## K

**Kafka:** software that receives messages from programs, stores them in order and lets other programs read them.  
*Example:* A delivery company's vans send their positions to Kafka. The map and the arrival-time program both read them.

**kernel:** the central part of an operating system (the main program that runs a computer, such as Windows or Linux). It controls the computer's hardware and decides which program gets to use that hardware, and when.  
*Example:* When a program saves a file, it does not write to the disk itself. It asks the kernel, and the kernel has the disk store the data.

**key (Kafka):** a value attached to a message that decides which part of a topic it goes to. Messages with the same key stay in order.  
*Example:* Every message about van 12 has the key "12", so the van's positions are read in the order they were sent.  
*Other meaning:* On a keyboard, a key is a button that is pressed.

**key (mainframe):** the field that identifies each record in a file, and is used to sort or find records.  
*Example:* In a file of employees, the employee number is the key.

**key (map or dictionary):** the unique name used to store and look up a value in a dictionary.  
*Example:* In a dictionary of phone extensions, "Ana" is a key and 101 is its value.

**known data issues:** a list of the problems already found in a set of data, so that the people using it are warned.  
*Example:* "Twelve customers have no phone number. Two orders from May are listed twice."

## L

**LAG:** in SQL (the language used to work with databases), a function that gives a value from an earlier row, so that it can be compared with the current one.  
*Example:* Beside today's temperature, `LAG` shows yesterday's, so the change is easy to work out.

**lagging indicator:** a measurement that shows a result after it has happened. Compare *leading indicator*.  
*Example:* The number of customers who left last year is a lagging indicator.

**last price:** the price at which something was most recently bought and sold.  
*Example:* The most recent sale of a share was at $20.05, so the last price is $20.05, even if buyers are now offering $20.00.

**layered architecture:** a design that divides a program into layers, each with its own job, where each layer uses only the one below it.  
*Example:* One layer receives requests, the next applies the rules, and the last one reads and writes the database.

**lazy loading:** loading part of a program or page only when it is needed, so that it starts faster.  
*Example:* A travel site downloads its map only when a visitor opens the map page.

**leading indicator:** a measurement that suggests what is likely to happen next. Compare *lagging indicator*.  
*Example:* A rise in the number of people starting a free trial suggests that sales will rise next month.

**least privilege:** the principle that each person or program should have only the permissions it needs, and no more.  
*Example:* A hotel cleaner's key opens the guest rooms but not the safe.

**library:** a collection of ready-made code that programmers can use in their own programs. The programmer's code decides when to use it, as opposed to a *framework*, which decides when to run the programmer's code.  
*Example:* A programmer uses a library to draw charts, and does not write the drawing code.

**lifecycle:** all the stages that something goes through, from beginning to end.  
*Example:* The lifecycle of a library loan is: requested, borrowed, returned.

**lifeline:** in a sequence diagram, a vertical line that stands for one person or part of the system. Time runs down the line.  
*Example:* A diagram of a card payment has three lifelines: customer, shop and bank.

**limit order:** an instruction to buy or sell something only at a stated price or better, as opposed to a market order, which is an instruction to buy or sell right away at the price available. "Better" means lower for a buyer and higher for a seller. If the price never gets there, the trade does not happen.  
*Example:* A share is selling for $52. A buyer places a limit order at $50. The order can be filled at $50 or less, but not at $51.

**limit price:** the price stated in a limit order: the most a buyer will pay, or the least a seller will accept.  
*Example:* A person offers to buy a share for no more than $50. The limit price is $50.

**linking table:** a database table that connects two other tables when each row in either one can be related to many rows in the other. It is also called a "junction table".  
*Example:* Students take many courses, and courses have many students. An `Enrollments` table holds one row for each student on each course.

**Linux:** an operating system (the main program that runs a computer), first released in 1991, that anyone can use and change for free. Many of the computers that run websites use it.  
*Example:* A company runs its website on ten computers, all using Linux.

**Linux VM:** a virtual machine (a computer that exists as software inside another computer) that runs the Linux operating system.  
*Example:* A person with a Windows laptop signs in to a Linux VM to practice Linux commands.

**list:** a collection of items kept in order, which can usually be added to and removed from.  
*Example:* A shopping list in a program could hold "milk", "eggs" and "bread".

**listener (load balancer):** the part of a load balancer that waits for requests of a certain kind and passes them on.  
*Example:* A listener accepts only encrypted web traffic and sends it to one of three servers.

**local area network (LAN):** a network of computers that are close together, such as in one home or building.  
*Example:* The computers in an office share one printer over the LAN.

**log:** a record that a program keeps of what it does, in time order.  
*Example:* "10:02 Program started. 10:05 Could not open file `prices.txt`."  
*Other meaning:* In mathematics, "log" is short for "logarithm".

**Logs Insights:** a part of CloudWatch (the monitoring product of Amazon Web Services) for searching logs.  
*Example:* A person searches for every line containing "error" in the past hour.

**loop:** a set of instructions that is repeated until some condition is met.  
*Example:* "While there are dirty plates, wash the next plate."

**low-fidelity prototype:** a rough, simple model of a design, made quickly to try out an idea. It leaves out details such as color.  
*Example:* Someone draws three phone screens on paper and asks a friend to "tap" on them.

## M

**machine instruction:** one command in the language that a computer's processor uses directly, made up of 1s and 0s.  
*Example:* A single line of a programming language could become five machine instructions.

**MAE (Mean Absolute Error):** a measure of how far predictions are from what actually happened. It is the average size of the errors, whether they are too high or too low.  
*Example:* A forecast is wrong by 2 degrees, 1 degree and 3 degrees on three days. The MAE is 2 degrees.

**magic number:** a number that appears in code with nothing to explain what it means.  
*Example:* `if (age > 17)` leaves the reader to guess why 17. `if (age >= ADULT_AGE)` does not.

**main (Git):** the usual name for the branch that holds the official version of a project.  
*Example:* A finished chapter is merged into `main`, where everyone can see it.

**mainframe:** a large, powerful central computer that can handle a very large amount of work for many users at once.  
*Example:* A bank uses a mainframe to process millions of card payments a day.

**map (data structure):** a collection in which each value is stored under a unique key. It is another name for a *dictionary*.  
*Example:* A map could store "Ohio": "Columbus" and "Texas": "Austin".

**market:** any place or system where buyers and sellers trade with each other.  
*Example:* A farmers' market brings together people selling vegetables and people buying them. A stock market does the same for shares.

**market data:** information about the prices of investments and how much of them is being traded.  
*Example:* "Bid $20.00, ask $20.05, last price $20.02, at 10:15 a.m."

**market open or closed:** whether a market is accepting trades at the moment. Orders sent while it is closed usually wait until it opens.  
*Example:* The main US stock exchanges open at 9:30 a.m. Eastern Time and close at 4 p.m. on business days.

**market order:** an instruction to buy or sell right away at the best price available, whatever that price is. Compare *limit order*.  
*Example:* A person wants 10 shares now. They place a market order and pay $20.05 each, the lowest price that anyone is asking.

**market value:** what something would be worth if it were sold at the current price.  
*Example:* A person holds 10 shares, and the current price is $22. The market value is $220, whatever they paid.

**market-data poller:** a program that asks a price service for the latest prices again and again, and passes them on to other programs.  
*Example:* Every ten seconds, it asks for the price of a share and sends the answer to the trading screen.

**masking (test data):** replacing private details with made-up ones, so that realistic data can be used safely for testing.  
*Example:* "Maria Lopez, 555-0142" becomes "Customer 17, 000-0000".

**master file (mainframe):** on a mainframe, the main, permanent file for a subject, which is updated from files of recent changes.  
*Example:* Each night, the day's deposits are applied to the master file of accounts.

**Maven:** a tool that builds Java programs. It gathers the outside code a program needs, compiles it, tests it and packages the result.  
*Example:* A programmer types `mvn package`, and Maven produces one file that is ready to run.

**memory:** the part of a computer that holds the data and programs it is using at the moment. Its contents are usually lost when the power goes off.  
*Example:* A letter that is being typed is in memory. It goes onto the disk when it is saved.

**merge:** to combine the changes made in one version of a set of files into another version.  
*Example:* One person rewrote chapter 1 and another corrected chapter 2. Merging gives one book with both changes.

**merge conflict:** a situation where two sets of changes to the same file cannot be combined automatically, because both changed the same part of it. A person has to decide what the final version should say.  
*Example:* Two people edit the first line of the same recipe. One changes "two eggs" to "three eggs", and the other changes it to "four eggs". The software cannot tell which one is right.

**Mermaid:** a tool that turns short text descriptions into diagrams.  
*Example:* `Wash --> Dry --> Fold` becomes three boxes joined by arrows.

**method:** in object-oriented programming, a function that belongs to a class, and is something its objects can do.  
*Example:* A `Dog` class has a method named `bark`. Calling `rex.bark()` makes Rex bark.

**microservice:** one of a set of small programs that together make up a larger system. Each does one job and can be changed and released separately. Compare *monolith*.  
*Example:* An online store has one program for the product list, one for payments and one for delivery.

**migration (database):** a saved, numbered script that makes one change to the structure of a database. Running the scripts in order brings any copy of the database up to date.  
*Example:* `003_add_phone_number.sql` adds a phone number column to the table of customers.

**milestone:** an important point that something reaches along the way from start to finish.  
*Example:* In building a house, "the roof is on" is a milestone.

**mock:** a pretend version of something that a program depends on, used in a test so that the test does not need the real one.  
*Example:* A test of a payment page uses a mock bank that always says "approved", so no real money moves.

**mock server:** a stand-in for a real server that returns prepared example answers, so that work can go on before the real one exists.  
*Example:* Asked for the weather in any city, a mock server always answers "20 degrees, sunny".

**module (NestJS):** in the NestJS framework, a class that groups the parts of a program that belong together, so that the framework knows how the program is organized.  
*Example:* The `BooksModule` of a library's program groups the code that receives requests about books with the code that looks them up.

**module (Node.js):** in Node.js, a file of code that can make chosen parts of itself available to other files.  
*Example:* The file `tax.js` holds the code that works out sales tax. The files for the shopping cart and the receipt both use it.  
*Other meaning:* More generally, a module is one part of a larger system, such as the "Receiving" section of a warehouse program.

**monolith:** a program that contains all the parts of a system in one unit, which is changed and released as a whole. Compare *microservice*.  
*Example:* An online store's product list, payments and delivery are all in one program. A change to any of them means releasing all of it.

**MoSCoW:** a way of sorting requirements by importance into four groups: Must have, Should have, Could have and Won't have (this time).  
*Example:* For a tent: it must keep out rain, it should be light, it could have a pocket, and it won't have a window.

**multiplicity:** in a class diagram, the numbers on a line that say how many of one thing can be related to another.  
*Example:* "1" at the Member end and "0..*" at the Loan end mean that one member can have any number of loans, including none.

**multi-stage build:** a way of building a container image in steps, where the tools used to build the program are left out of the final image. The result is smaller.  
*Example:* The first stage compiles the program with a large set of tools. The second stage copies in only the finished file.

**MyBatis:** a tool that lets a Java program run database commands that the programmer has written, and turns the results into objects.  
*Example:* The programmer writes the command that finds overdue books, and MyBatis returns a list of `Book` objects.

## N

**NAT Gateway:** in Amazon Web Services, a part of a private network that lets computers inside it reach the internet, while nobody on the internet can start a connection to them.  
*Example:* A private server downloads an update through the NAT Gateway, but a stranger cannot connect to that server.

**native application:** a program made for one kind of device or operating system, and installed on it. A website, by contrast, opens in a browser.  
*Example:* A bank's iPhone app is downloaded from the App Store. It won't run on an Android phone.

**NestJS:** a framework for building the back end of web applications in TypeScript.  
*Example:* A team uses NestJS to build the program that signs people in.

**network:** two or more computers connected together so that they can exchange data.  
*Example:* Two laptops and a printer connected to the same Wi-Fi form a network.

**NFR (non-functional requirement):** another name for a *non-functional requirement*.

**Node.js:** a program that runs JavaScript outside a web browser, often on a server.  
*Example:* A programmer writes a small web server in JavaScript and runs it with Node.js.

**non-blocking:** describes an operation that lets the program carry on with other work and collect the result later. Compare *blocking*.  
*Example:* A person leaves a message and gets on with their day until the other person calls back.

**non-functional requirement:** a statement of how well a system must work, such as how fast, how secure or how easy to use. It is often shortened to "NFR". Compare *functional requirement*.  
*Example:* "The search results appear within two seconds."

**normalization:** organizing the tables of a database so that each fact is stored in only one place.  
*Example:* A customer's address is kept once in the `Customers` table, and not repeated on each of their 50 orders.

**NoSQL:** describes databases that store data in some way other than linked tables.  
*Example:* One kind stores each customer as a separate document, and two documents do not need to have the same fields.

**noun and verb pass:** a way of starting a design by going through a description and marking the nouns, which may be things to store, and the verbs, which may be actions or relationships.  
*Example:* "A member borrows a book." The nouns are "member" and "book". The verb is "borrows".

**null:** a marker that means a piece of data has no value. The value may be missing, unknown or left out on purpose. Null is not the same as zero or an empty piece of text, which are both values.  
*Example:* A form asks, "How many children do you have?" Someone who types 0 has given a value. If they skip the question, the value is null.

## O

**OAC (origin access control):** a setting that lets CloudFront read files from a private storage bucket, while nobody else can open the bucket directly.  
*Example:* Visitors can see a picture through the website, but the storage address of the same picture is refused.

**object:** in object-oriented programming, one thing in a program that holds its own information and has actions it can perform.  
*Example:* A `Dog` object has the name "Rex" and the age 4, and can bark.

**object-oriented programming (OOP):** a way of writing programs as a set of objects, each with its own information and actions, that work together. Compare *procedural programming*.  
*Example:* A game has a `Player` object, some `Enemy` objects and a `Door` object. The player opens the door.

**observability:** how well you can tell what is happening inside a running system from the information it gives out.  
*Example:* A site is slow. Its logs and measurements show that one database question is taking ten seconds.

**observable:** in Angular and similar tools, something that can deliver a series of values over time. Other code asks to be told about each new value.  
*Example:* A stock-price observable sends a new number each time the price changes, and the screen updates.

**offset:** in Kafka, the number that says where a message is in its sequence. A program uses it to remember how far it has read.  
*Example:* A program stops after reading message 120. When it restarts, it carries on from 121.

**OLAP:** the use of a database to study large amounts of past data, for example for reports. It stands for "Online Analytical Processing". Compare *OLTP*.  
*Example:* A manager asks, "What were our sales by region in each of the last five years?"

**OLTP:** the use of a database to handle many small, everyday changes quickly. It stands for "Online Transaction Processing". Compare *OLAP*.  
*Example:* Hundreds of shoppers place orders at the same time, and each order is saved in a moment.

**open source:** describes software whose source code is available for anyone to use, study, change and share.  
*Example:* Linux is open source. Thousands of people around the world have improved it.

**OpenAPI:** a standard format for describing an API, so that both people and tools can read the description.  
*Example:* A tool reads an OpenAPI file and produces a web page listing every request the API accepts.

**operating system (OS):** the main program that runs a computer. It controls the equipment and lets other programs be installed and run. Windows, macOS and Linux are operating systems.  
*Example:* A person double-clicks on a game. The operating system loads it and gives it part of the computer's memory.

**option (command line):** an extra word or letter added to a typed command to change what it does. It is also called a *flag*.  
*Example:* In `sort -r names.txt`, the option `-r` sorts the names in reverse order.

**order:** in finance, an instruction to a broker to buy or sell a certain amount of an investment.  
*Example:* "Buy 10 shares of this company."  
*Other meaning:* In everyday English, order is the way things are arranged, one after another.

**order lifecycle:** the stages an order goes through from the moment it is placed until it is finished.  
*Example:* An order is placed, checked, accepted, carried out, recorded and settled.

**order status:** a word that says where an order is at the moment.  
*Example:* An order that is waiting has the status ACCEPTED. When it has been carried out, the status is FILLED.

**order ticket:** the form or screen on which a person enters the details of an order.  
*Example:* An order ticket has boxes for the name of the investment, "buy" or "sell", and the quantity.

**origin (web):** the combination of protocol, host name and port in a web address. Browsers use it to decide whether two pages belong to the same site.  
*Example:* `https://shop.com/cart` and `https://shop.com/help` have the same origin. `https://bank.com` has a different one.

**ORM (Object-Relational Mapper):** a tool that converts between the objects in a program and the rows in a database, so that the programmer writes fewer database commands.  
*Example:* A program changes a customer's phone number on an object, and the ORM updates the matching row.

**OTC (over the counter):** describes trades made directly between parties, usually through dealers, and not on a stock exchange.  
*Example:* The shares of a very small company are not listed on an exchange. A person buys them OTC, through a dealer.

**outcome (product):** the change in people's lives or in a business that a product brings about. Compare *output*.  
*Example:* The output is a new online form. The outcome is that customers wait two days for an answer, where they used to wait ten.

**outlier:** a value that is very different from the others in a set of data.  
*Example:* Nine houses on a street sold for about $300,000, and one sold for $3 million. The last is an outlier.

**output (product):** the thing that a team makes or delivers. Compare *outcome*.  
*Example:* A team delivers a new search page. The page is the output.  
*Other meaning:* In computing, output is the data that a computer sends out, such as what appears on its screen.

**OWASP Top 10:** a list of the ten most serious kinds of security risk in web applications, published by a not-for-profit organization, the Open Worldwide Application Security Project, and updated every few years.  
*Example:* "Broken access control", where people can see or do things they should not, is on the list.

## P

**PaaS:** a kind of cloud service in which the provider runs the computers and the basic software, and the customer supplies only their own program. It stands for "Platform as a Service". Compare *IaaS* and *SaaS*.  
*Example:* It is like renting a kitchen that is already equipped. The cook brings only the food and the recipes.

**package:** a program, or some ready-made code, bundled with the information needed to install it.  
*Example:* On Ubuntu Linux, a person installs the package `tree` to get a command that draws a folder's contents.

**package manager:** a tool that finds, installs, updates and removes packages, including any others that they need.  
*Example:* On Ubuntu, `apt install tree` downloads the program and installs it.

**packet:** a small piece of data sent over a network. Large pieces of data are split into packets, which are put back together when they arrive.  
*Example:* A photo is sent as several hundred packets, and the receiving computer rebuilds it.

**pandas:** a library (a collection of ready-made code) for the Python language, used to work with tables of data.  
*Example:* With pandas, one line of Python can work out the average price in a table of 10,000 houses.

**parallelism:** doing several tasks at the same instant. Compare *concurrency*.  
*Example:* Two cooks work side by side. One makes the soup while the other makes the salad.

**Parameter Store:** an Amazon Web Services product that keeps settings and other values outside a program, where the program can look them up.  
*Example:* A program looks up the address of its database in Parameter Store each time it starts.

**parameterized query:** a database command with gaps for the values, which are sent separately. Whatever a person types is treated only as data and never as part of the command.  
*Example:* `SELECT * FROM books WHERE title = ?` is sent with the value "Emma".

**partial fill:** when only part of an order is carried out, because not enough was available at the right price.  
*Example:* A person orders 100 shares, but only 60 are for sale at their price. They get a partial fill of 60.

**partition (Kafka):** one of the parts that a topic (a named stream of messages) is divided into, so that several programs can share the work of reading it. Order is guaranteed only within a partition.  
*Example:* A topic with three partitions can be read by three copies of a program at once.

**patch:** a small piece of code that fixes a problem in a program, or adds something to it, without replacing the whole program.  
*Example:* A game company sends out a patch that fixes a crash on level 3.

**path:** the text that says where a file or folder is stored. It lists each folder on the way, separated by slashes.  
*Example:* `/home/ana/recipes/soup.txt`

**PATH (environment variable):** a setting that lists the folders where the operating system looks for a program when someone types its name.  
*Example:* A person types `python` and is told that it is not found. The folder that holds Python is not in their PATH.

**payload:** the main content of a message, as opposed to the standard information wrapped around it.  
*Example:* In a message that says "ID 88, sent at 14:05, parcel 118 delivered", the payload is "parcel 118 delivered".

**peer review:** having a colleague check a piece of work and say what could be improved.  
*Example:* One analyst asks another to read a set of requirements before the customer sees them.

**penetration testing:** having security specialists try to break into a system, with the owner's permission, to find weaknesses before criminals do.  
*Example:* A company hires a firm for a week. The firm gets in through an old test account, and the company closes it.

**performance testing:** checking how fast and how steadily a system works when many people use it.  
*Example:* A tool imitates 5,000 shoppers at once, and the team measures how long each page takes.

**permission:** a setting that says whether a person or program is allowed to do something.  
*Example:* A user has permission to read a file but not to change it.

**persona:** a made-up but realistic person who represents a group of users. It is based on research, and helps a team remember who it is designing for.  
*Example:* "Rosa, 68, does her banking on a tablet and finds small text hard to read."

**pipeline (delivery):** a series of automatic steps that takes a change to a program from the programmer to the users, for example build, test and release.  
*Example:* A test fails at step 2 of the pipeline, so the change goes no further.  
*Other meaning:* In data work, a pipeline is a series of steps that moves data from one place to another and prepares it for use.

**PITR (point-in-time restore):** returning a database to exactly how it was at a chosen moment in the past.  
*Example:* Someone deletes a table by mistake at 3:05 p.m. The team restores the database to how it was at 3:04.

**Placed (milestone):** the point in an order's life when the client sends it to the broker.  
*Example:* A client fills in "Buy 5 shares" and presses "Submit".

**planning poker:** a way for a team to estimate the size of a task. Everyone chooses a number in private, all the numbers are shown at once, and the differences are discussed.  
*Example:* Four people say 3 and one says 13. The fifth person knows about a problem the others had missed.

**Playwright:** a tool, made by Microsoft, that controls a web browser automatically to test a website.  
*Example:* A Playwright test opens a page, types a name into a form, presses "Send" and checks for a thank-you message.

**poison message:** a message that a program can never process, however many times it tries.  
*Example:* A message that should contain a date says "banana". Every attempt to read it fails.

**polymorphism:** in object-oriented programming, being able to use different types of object in the same way, with each one responding in its own way.  
*Example:* A program tells every animal to `speak()`. The dog barks and the cat meows.

**port:** a number that identifies one program on a computer, so that data arriving over a network reaches the right one.  
*Example:* One computer runs a website and an email program. Data sent to port 443 goes to the website, and data sent to port 25 goes to the email program.  
*Other meaning:* In hardware, a port is a socket on a computer where a cable or device is plugged in.

**portfolio service:** a program that works out what a client owns and what it is worth now.  
*Example:* A client holds 10 shares. The program looks up the current price of $22 and reports a value of $220.

**position:** the amount of one investment that a client currently has. It is also called a *holding*.  
*Example:* After buying 10 shares and selling 4, a client's position is 6 shares.

**Postgres (PostgreSQL):** a free, open-source program for creating and running databases that store data in linked tables.  
*Example:* A bike shop keeps its customers and repairs in a Postgres database.

**Postman:** a program for sending requests to an API by hand and looking at the responses.  
*Example:* A tester uses Postman to ask a weather service for the forecast, and checks that the response is right.

**PowerShell:** a program from Microsoft, included with Windows, for controlling a computer by typing commands.  
*Example:* In PowerShell, `Get-ChildItem` lists the files in a folder.

**precision (classification):** of all the things a system picked out, the share that it was right about. Compare *recall*.  
*Example:* A spam filter marks 10 emails as spam, and 9 of them really are. Its precision is 90%.

**preventive control:** a check that stops an error or wrongdoing before it can happen. Compare *detective control*.  
*Example:* A cash machine refuses to pay out more than the account holds.

**price:** the amount of money that one unit of something is bought or sold for.  
*Example:* A share has a price of $20, so 10 shares cost $200.

**primary key:** the column, or set of columns, in a database table whose value is different for every row, so that it identifies each one.  
*Example:* In a table of library members, each person has a different member number.

**priority:** how soon something should be dealt with compared with other things. Compare *severity*.  
*Example:* The company's name is misspelled on its home page. It is a small fault, but its priority is high.

**private subnet:** a section of a cloud network that cannot be reached directly from the internet.  
*Example:* A company keeps its database in a private subnet. Only its own programs can connect to it.

**PrivateLink:** an Amazon Web Services product that connects a private network to another service without using the public internet.  
*Example:* A private server saves its files to a storage service through PrivateLink.

**problem framing:** stating clearly what the real problem is, and for whom, before looking for solutions.  
*Example:* "We need a bigger parking lot" becomes "Staff cannot find a space between 8 and 9 a.m."

**procedural programming:** a way of writing programs as a series of steps for the computer to carry out in order. Compare *object-oriented programming*.  
*Example:* "Ask for the price. Work out the tax. Add them. Print the total."

**process ID (PID):** the number that an operating system gives to each running process, to tell them apart.  
*Example:* A program has stopped responding. A person finds that its PID is 4312, and tells the computer to end process 4312.

**process (operating system):** a program that is running, together with the memory and other things it is using.  
*Example:* A person opens the same calculator program twice. There is one program but two processes.

**producer (messaging):** a program that sends messages for other programs to read. Compare *consumer*.  
*Example:* A thermometer program sends the temperature every minute. It does not know which programs will use it.

**Product Owner:** the person who speaks for the customer on a team and decides what is worked on first.  
*Example:* The team could fix the search or add a chart. The Product Owner decides that the search comes first.

**production (prod):** the environment (the computers and settings) where the real users use the finished program.  
*Example:* A new feature has been tested for a week. On Monday it goes into production, and customers can use it.

**profiling (data):** examining a set of data to find out what it contains and what is wrong with it.  
*Example:* Profiling shows that a customer list has 5,000 rows, that 40 have no email address and that 12 are repeated.

**profit and loss (P&L):** how much money has been made or lost.  
*Example:* A person buys something for $200 and sells it for $230. Their P&L is a profit of $30.

**program resources:** the things a running program uses, such as memory, processing time and files.  
*Example:* A video editor uses so much memory that the other programs slow down.

**programming language:** a language for writing instructions that a computer can carry out.  
*Example:* Python, Java and JavaScript are programming languages.

**project (Jira):** in Jira, a collection of related work items with its own name and short code.  
*Example:* All the work on a shop's website is in a project with the code SHOP.

**promise (JavaScript):** an object that stands for a result that is not ready yet. Later it will hold either the result or an error.  
*Example:* A program asks for a photo and immediately gets a promise. A second later, the promise holds the photo.

**prompt:** the question or instructions that a person gives to an AI assistant.  
*Example:* "Summarize this letter in three sentences" is a prompt.  
*Other meaning:* On a command line, the prompt is the text or symbol that shows the computer is ready for a command.

**protocol:** an agreed set of rules that computers follow so that they can exchange data.  
*Example:* Web browsers and web servers both follow the HTTP protocol, so any browser can talk to any server.

**provider (NestJS):** in the NestJS framework, a class that does some of a program's work, and that the framework supplies to any other part that needs it.  
*Example:* A `PasswordChecker` provider is handed to the part of the program that signs people in.

**pseudocode:** the steps of a program written in ordinary words, laid out like code but not in any real programming language.  
*Example:* "FOR each guest: IF the guest is under 12, add a child's meal. OTHERWISE, add an adult's meal."

**public subnet:** a section of a cloud network that has a direct route to and from the internet.  
*Example:* The part of a system that receives visitors' requests is in a public subnet, and the database is in a private one.

**publish after commit:** a rule that a program first saves a change in its database, and only then announces it to other programs. That way nothing is announced that did not happen.  
*Example:* A shop saves an order and then tells the warehouse. If the saving fails, the warehouse hears nothing.

**pull (Git):** to bring the latest changes from a team's shared copy of a project to the copy on your own computer, and combine them with your work.  
*Example:* Before starting work each morning, a writer pulls the changes that the editor made the night before.

**pull request (PR):** a request to add your changes to the main version of a project, so that other people can review them first.  
*Example:* A programmer opens a pull request with a fix. A teammate reads it and approves it, and it is merged.

**push (Git):** to send the changes you have committed (saved with a short message) on your own computer to a team's shared copy of a project.  
*Example:* A writer finishes a chapter, commits it and pushes it, and the editor can then see it.

**Python:** a widely used programming language, first released in 1991, that is known for being easy to read.  
*Example:* `print("Hello")` is a complete Python program.

## Q

**QA (quality assurance):** the work done to make sure that a product meets the standard expected of it. In software, much of this is testing.  
*Example:* A QA team tries a new app on ten kinds of phone before it is released.

**quality gate:** an automatic check that stops a change from going any further if it does not meet a set standard.  
*Example:* A change is blocked because only 60% of its code is covered by tests, and the limit is 80%.

**quantity:** how many units of something there are.  
*Example:* In an order for 10 shares, the quantity is 10.

**quarantine (data):** setting bad data aside, with a note of what is wrong, so that the rest can be used.  
*Example:* Three of 1,000 rows have no date. They are put in a separate file, and the other 997 are loaded.

**query (SQL):** a request to a database, written in SQL (the language used with many databases). It usually asks for information, and the database sends back the rows that match.  
*Example:* A librarian runs a query that lists every book due back this week.

**query string:** the part of a web address after the question mark. It carries extra information for the server.  
*Example:* In `example.com/books?author=austen`, the query string is `author=austen`.

**queue:** a line of items waiting to be dealt with. The first one in is the first one out.  
*Example:* Three people send pages to the same printer. The pages are printed in the order they arrived.

**quote:** the prices at which something can currently be bought and sold. It normally gives the *bid* and the *ask*.  
*Example:* "Bid $10.00, ask $10.05."

**quote currency:** the second currency named in a currency pair. The price is stated in this currency.  
*Example:* In EUR/USD, the US dollar is the quote currency. A price of 1.10 means $1.10 for each euro.

**quote time:** the moment at which a quoted price was correct.  
*Example:* A price of $20.05 has a quote time of 10:15:02. At 10:30 it may no longer be right.

## R

**RAID log:** a list that a project team keeps of its Risks (things that might go wrong), Assumptions (things believed but not confirmed), Issues (things that have gone wrong) and Dependencies (things needed from others).  
*Example:* Risk: "It may rain on the day of the fair." Dependency: "The city must approve our permit."

**RANK:** in SQL (the language used to work with databases), a function that numbers rows from first to last. Rows that tie get the same number, and the next number is skipped.  
*Example:* Scores of 90, 85, 85 and 70 are ranked 1, 2, 2 and 4.

**rate limit:** the most requests that a service will accept from one user in a given time.  
*Example:* A weather service allows 60 requests a minute. The 61st is refused.

**RBAC (role-based access control):** giving permissions to roles, and then giving each person a role, as opposed to setting permissions person by person.  
*Example:* Everyone with the role "nurse" can read patients' charts. A new nurse gets the role, and the access comes with it.

**RDS (Relational Database Service):** an Amazon Web Services product that sets up and looks after databases, including backups and updates.  
*Example:* A small team uses RDS, so nobody has to install the database or remember to back it up.

**React:** a JavaScript library for building the parts of a website that people see and use. It was created at Facebook.  
*Example:* A news site uses React, so the list of stories updates without the page being reloaded.

**reactive forms:** in Angular, a way of building forms in which the fields and their rules are set out in the program's code.  
*Example:* A rule in the code says that the email box must contain "@". The "Send" button stays off until it does.

**read (permission):** permission to open a file and see what is in it, but not to change it.  
*Example:* A company's rules are in a file that every employee can read, but only one person can edit.

**read replica:** a copy of a database, kept up to date, that is used only for reading, so the main database has less work to do.  
*Example:* Shoppers' orders go to the main database, while the managers' reports use the read replica.

**README:** a text file that explains what a project is and how to use it. It is normally the first thing to read.  
*Example:* A README says: "This program converts recipes to metric units. To start it, type `run`."

**read-only transaction:** a session with a database in which data can be looked at but not changed.  
*Example:* An analyst studies live customer records in a read-only transaction, so a typing mistake cannot damage them.

**realized:** describes a profit or loss that has become fixed, because the investment has been sold. Compare *unrealized*.  
*Example:* A share bought for $20 is sold for $25. The $5 profit is realized, and later price changes do not affect it.

**real-time:** describes data that is available as soon as it is produced, with almost no delay.  
*Example:* A map shows a bus moving as it moves, not where it was an hour ago.

**recall (classification):** of all the things a system should have found, the share that it did find. Compare *precision*.  
*Example:* There were 20 spam emails, and the filter caught 15. Its recall is 75%.

**reconciliation:** comparing two records of the same thing to make sure that they agree, and looking into any differences.  
*Example:* A shop compares the money in its cash register with the total of its receipts at the end of the day.

**reconstruct:** to work out exactly what happened, step by step, from the records.  
*Example:* A client says they never placed an order. The firm goes through its log to see when it was sent and from which account.

**record:** a set of related information about one thing, kept together. In a database table, it is one row.  
*Example:* One record in a contact list holds one person's name, phone number and address.

**record (mainframe):** one line of a mainframe file, holding the information about one item.  
*Example:* Each record in a payroll file holds one employee's number, name and salary.

**record of intent:** a record that someone has asked for something, saved before the work is done. Nothing is lost if the work fails.  
*Example:* A restaurant writes an order down before cooking it. If the stove breaks, the order is still known.

**recordkeeping:** creating and looking after accurate records of what a business has done.  
*Example:* A clinic writes down every appointment and keeps the records for the number of years the law requires.

**refactoring:** changing how code is written, to make it easier to read or change, without changing what it does.  
*Example:* A programmer splits a 200-line function into five short ones. The program works exactly as it did before.

**reference API:** a complete, working example of an API that people can learn from and test against.  
*Example:* New programmers send practice requests to a reference API before they build their own.

**refinement (backlog):** a regular meeting where a team goes through upcoming work to make it clearer, divide up anything too large and estimate its size. Also called *backlog grooming* or *story time*.  
*Example:* "Improve the menu" becomes three smaller tasks, each with a size.

**refresh token:** a piece of data that a program can exchange for a new access token when the old one runs out, so that the person does not have to sign in again.  
*Example:* A person signs in to an app once and is still signed in a week later.

**region:** in Amazon Web Services, a part of the world where the company has a group of data centers (buildings full of computers).  
*Example:* A Japanese shop puts its website in the Tokyo region, so it is close to its customers.

**regression suite:** a set of tests that is run after every change, to make sure that nothing that used to work has been broken.  
*Example:* After a change to the payment page, all 300 tests are run, including those for the search page.

**regression test:** a test that checks that something that used to work still works after a change.  
*Example:* After the menu is redesigned, a tester checks that people can still sign in.  
*Other meaning:* In statistics, "regression" is a way of describing how one thing changes when others change.

**regulator:** an organization that makes sure businesses in an industry follow the rules.  
*Example:* In the US, the Securities and Exchange Commission is a regulator of the investment industry.

**regulatory context:** the laws, rules and regulators that apply to a business.  
*Example:* For a US broker, it includes federal securities laws, the Securities and Exchange Commission and FINRA.

**regulatory transaction report:** a report of trades that a financial firm must send to a regulator.  
*Example:* At the end of each day, a firm sends a file that lists the time, price and quantity of every trade.

**REJECTED:** the order status that means the order was refused and will not be carried out.  
*Example:* A client with $100 tries to buy $500 of shares. The order is REJECTED.

**rejection reason:** the explanation of why an order was refused.  
*Example:* "Not enough cash: this order costs $500 and you have $100."

**relative path:** a file path that starts from the folder you are working in now. Compare *absolute path*.  
*Example:* From the folder `/home/ana`, the relative path `recipes/soup.txt` leads to `/home/ana/recipes/soup.txt`.

**release strategy:** the plan for how a new version of a program will reach its users: all at once, or little by little.  
*Example:* A new version goes to 5% of users first. If there are no problems after a day, everyone gets it.

**remote (Git):** a copy of a project that is kept somewhere else, usually on a website, and that a team uses to share its changes.  
*Example:* Three writers each have a copy of a book on their laptops. The remote is the copy on a website, where they all send their changes.

**repository (Git):** a project's files together with the full history of their changes, kept by Git. It is often shortened to "repo".  
*Example:* A cookbook's repository holds every chapter and every past version of each one.

**repository (layer):** the part of a program that reads from and writes to the database, so that the rest of the program does not have to.  
*Example:* The rest of the program says, "Give me book 42." Only the repository knows how to ask the database for it.

**repository (package):** a place on the internet where packages are stored, and from which package managers download them.  
*Example:* Typing `apt install tree` on Ubuntu downloads the program from a package repository.

**request (HTTP):** a message from a browser or other program asking a web server for something. Compare *response*.  
*Example:* Typing in a web address makes the browser send a request for that page.

**request quota:** the total number of requests that a user may make to a service in a longer period, such as a day.  
*Example:* A map service allows 1,000 requests a day. After that, the user has to wait until tomorrow.

**request-driven:** describes a design in which one program asks another for something and waits for the answer. Compare *event-driven architecture*.  
*Example:* A travel app asks a hotel's system whether a room is free, and shows nothing until the answer comes.

**requirement:** something that a product must do or be.  
*Example:* "The door must be wide enough for a wheelchair."

**resource (REST):** a thing that has its own address in a web API, such as one customer or a list of orders.  
*Example:* `/books/42` is the address of one resource: book 42.

**response (HTTP):** the message that a web server sends back after a request. It includes a code that says whether the request worked. Compare *request*.  
*Example:* The server sends back the code 200, which means "OK", together with the page.

**responsible AI evidence:** a record of how artificial intelligence was used in a piece of work: what it was asked, how its answers were checked, and what was changed.  
*Example:* "We asked for a first draft of the test cases, checked each one against the requirements and removed two that were wrong."

**REST (Representational State Transfer):** a common style for designing web APIs, in which each thing has its own address and the standard web methods are used to read or change it.  
*Example:* `GET /books/42` reads book 42, and `DELETE /books/42` removes it.

**retail client:** a person who invests for themselves or their family, as opposed to a company or a professional investor.  
*Example:* A teacher who buys shares with their savings is a retail client. A pension fund is not.

**retention (messages):** how long a messaging system keeps messages before deleting them.  
*Example:* With a retention of seven days, a program that was switched off for the weekend can still read everything it missed.

**retrospective (retro):** a meeting at the end of a period of work where a team discusses what went well, what did not and what to change.  
*Example:* A team agrees that its meetings are too long, and decides to limit them to 15 minutes.

**retry with backoff:** trying something again after it fails, and waiting longer each time.  
*Example:* A program cannot reach a server. It tries again after 1 second, then 2, then 4, then 8, and then gives up.

**return (function):** to finish a function and hand its result back to the code that called it.  
*Example:* `add(2, 3)` returns 5.

**return (investing):** the money made or lost on an investment over a period of time. It is often given as a percentage of the amount invested.  
*Example:* A person invests $200. A year later, the investment is worth $210. The return is $10, or 5%.

**RICE scoring:** a way to compare ideas by giving each one a score. The score is Reach (how many people) times Impact (how much it helps each one) times Confidence (how sure you are), divided by Effort (how much work it takes).  
*Example:* An idea that reaches 1,000 people, with impact 2, confidence 80% and effort 4, scores 400.

**risk:** the possibility that something bad will happen. In investing, it is the possibility of losing money.  
*Example:* A person puts all their savings into one company. If the company fails, they could lose everything.

**risk list:** a list of the things that might go wrong in a project, with who is watching each one and what will be done about it.  
*Example:* "The venue might cancel. Owner: Ben. Plan: keep a second venue on hold."

**risk profile:** a description of how much risk an investor is willing and able to take.  
*Example:* A person who needs their money next year has a cautious risk profile.

**risk types (trading):** the main kinds of risk in trading. They include market risk (prices move the wrong way), credit risk (the other side does not pay), operational risk (a mistake or a system failure) and compliance risk (a rule is broken).  
*Example:* Entering 1,000 shares by mistake when the client asked for 100 is an operational risk that came true.

**RMSE (Root Mean Squared Error):** a measure of how far predictions are from what actually happened, in which large errors count for more than small ones. Each error is squared, the squares are averaged, and the square root of that average is taken.  
*Example:* Two forecasts each miss by 5 degrees on average, but one had a single miss of 20 degrees. That one has the higher RMSE.

**role:** in computer security, a named set of permissions that can be given to people or programs.  
*Example:* The role "editor" allows a person to change articles. The role "reader" does not.

**role and permission matrix:** a table that shows what each kind of user is allowed to do.  
*Example:* The rows are actions, such as "View report" and "Delete report", and the columns are roles, such as "Manager" and "Clerk".

**rollback:** going back to the previous version after something goes wrong.  
*Example:* A new version of a website crashes, and ten minutes later the old one is running again.

**rolling deployment:** replacing the running copies of a program with a new version one at a time, so that some copies are always working.  
*Example:* With four copies running, the first is updated and checked, then the second, and so on. Visitors notice nothing.

**root cause:** the real, underlying reason for a problem, as opposed to its visible effects.  
*Example:* A room keeps flooding. Mopping deals with the effect. The root cause is a cracked pipe.

**root (file system and user):** on Linux, two different things. The root of the file system is the top folder, written `/`, which contains all the others. The root user is the account that is allowed to do anything on the computer.  
*Example:* `/home` is a folder in the root of the file system. Only the root user can delete another person's files.

**route guard:** a check that runs before a screen is shown and decides whether this person may see it.  
*Example:* A visitor who has not signed in opens `/my-orders` and is sent to the sign-in screen.

**route (web application):** a rule that connects a web address to the screen that should be shown.  
*Example:* The route `/help` shows the help screen.

**router (Angular):** the part of the Angular framework that shows the right screen for each web address without reloading the whole page.  
*Example:* A person clicks "Help". The address changes to `/help`, and only the middle of the page changes.

**router (network):** a device that passes data between networks, such as between a home network and the internet.  
*Example:* A family's phones and laptops all reach the internet through one router.

**row (database):** one entry in a database table, holding the information about one thing. It is also called a record.  
*Example:* In a table of library members, each row holds one member's number, name and phone number.

**ROW_NUMBER:** in SQL (the language used to work with databases), a function that gives each row in a group a different number, starting from 1.  
*Example:* Each customer's orders are numbered from newest to oldest. Keeping only number 1 gives each customer's latest order.

**running total:** a total that is updated with each new item in a series.  
*Example:* Deposits of $10, $20 and $5 give running totals of $10, $30 and $35.

**runtime:** the time when a program is running, as opposed to when it is being written or compiled. The word is also used for specialized software that a program needs in order to run on a specific operating system.  
*Example:* A program tries to divide by zero. The mistake was not noticed when it was written, and appears only at runtime.

## S

**S3 (Simple Storage Service):** an Amazon Web Services product for storing files of any kind.  
*Example:* A museum stores 50,000 photographs in S3.

**SaaS:** a kind of cloud service in which the provider runs a complete program and the customer simply uses it over the internet. It stands for "Software as a Service". Compare *IaaS* and *PaaS*.  
*Example:* Reading email in a web browser is using SaaS. It is like eating in a restaurant, where everything is done for you.

**salt (security):** random data added to a password before it is hashed (turned into a scrambled value), so that two people with the same password do not get the same result.  
*Example:* Two people both choose "sunshine". Because each has a different salt, the stored values look nothing alike.

**SAST (Static Application Security Testing):** automatically reading a program's source code to find security weaknesses, without running the program.  
*Example:* The tool points to line 40, where a password has been written directly into the code.

**scenario (Gherkin):** one worked example of how a system should behave, written with Given, When and Then.  
*Example:* "Scenario: Late return. Given a book that is 3 days late, When it is returned, Then a fine of $1.50 is added."

**schema:** the structure of a database: its tables, the columns in each one, and how they are related.  
*Example:* A library's schema has the tables `Members`, `Books` and `Loans`.

**schema version:** a number that says which layout a message or database uses, so that programs know how to read it.  
*Example:* Version 1 of a message has a single "name". Version 2 has "first name" and "last name".

**scope pressure:** repeated requests to add more to a project than was agreed.  
*Example:* Halfway through a kitchen remodel, the owner asks, "Could you do the bathroom as well?"

**screen reader:** a program that reads aloud what is on a screen, so that a person who cannot see it can use the computer. The person moves around with the keyboard.  
*Example:* On a sign-up form, the screen reader says "Email, edit box", and the person types an address.

**screen specification:** a document that describes one screen in full: what it shows, what each part does and what happens when something goes wrong.  
*Example:* "If the card is declined, show a message beside the card number and keep everything else the person typed."

**script:** a set of instructions, usually short, that carries out a task automatically.  
*Example:* A script renames 500 photos so that each file name starts with the date.

**Scrum:** a popular way of doing Agile project management. A small team works in short, fixed periods called sprints, with set roles and regular meetings.  
*Example:* A team plans on Monday, meets for 15 minutes each day, and shows its finished work two weeks later.

**Scrum Master:** the person who helps a Scrum team work well together, by running its meetings and clearing away whatever is slowing it down.  
*Example:* Two people on a team can't start because they're waiting for a password. The Scrum Master finds out who can give it to them.

**SDLC (Software Development Life Cycle):** the stages that software goes through, from the first idea to being used and improved. A common version has seven: discovery, requirements and analysis, design, build, test, release and deploy, and operate and improve.  
*Example:* An app idea is studied, designed, built, tested and released, and is then kept up to date for years.

**SEC:** the Securities and Exchange Commission, the US government agency that oversees the investment markets and protects investors.  
*Example:* Before a company can sell its shares to the public, it generally has to register with the SEC.

**second line:** in the three lines of defense, the risk and compliance teams who set the rules and check that the rest of the business follows them.  
*Example:* The compliance team at a bank reviews the way its branches open new accounts.

**secret:** in computing, a piece of private data that gives access to something, such as a password or a key.  
*Example:* The password that a program uses to open its database is a secret. It should not be written in the code.

**secret scanning:** automatically looking through code for passwords and keys that should not be there.  
*Example:* A programmer leaves a password in a file. The scan finds it and blocks the change.

**Secrets Manager:** an Amazon Web Services product that stores passwords and other secrets safely, and can change them automatically.  
*Example:* A program asks Secrets Manager for the database password each time it starts, so the password is never in the code.

**security group:** in Amazon Web Services, a set of rules that says what network traffic may reach a resource, such as a server or database.  
*Example:* A rule says that only the web server may connect to the database. Any other connection is blocked.

**security (investment):** an investment that can be bought and sold, such as a stock or a bond.  
*Example:* A person who owns shares in two companies and one government bond owns three securities.  
*Other meaning:* In computing, security means protecting computers and data from people who should not have access to them.

**seed data:** data loaded into a new database so that there is something to work or test with.  
*Example:* A new library system is filled with 20 made-up members and 100 books.

**self-directed (investing):** describes investing where the person makes their own decisions about what to buy and sell. Compare *advised*.  
*Example:* A person reads about several companies, chooses one, and buys its shares through an app.

**sell:** in trading, to give up an investment in return for money. Also, one of the two sides of an order. The other is *buy*.  
*Example:* A person places an order to sell 5 shares. If it is filled, their holding goes down and their cash goes up.

**sequence diagram:** a drawing that shows which parts of a system send messages to each other, and in what order. Time runs from top to bottom.  
*Example:* A diagram of a card payment shows the shop asking the bank, the bank answering "approved", and then the shop printing a receipt.

**server:** a computer or program that provides data or a service to others, called clients.  
*Example:* When a person opens a web page, a server sends the page to their browser.

**service (operating system):** a program that runs in the background, usually started automatically with the computer.  
*Example:* A service checks for updates every night without anyone opening it.

**service (software):** a program that does a particular job for other programs, which send it requests.  
*Example:* A shop's website asks a payment service to charge a card.

**session (website):** the period between signing in to a website and being signed out of it.  
*Example:* A person leaves a banking site open and goes to lunch. The site ends the session, and they have to sign in again.

**set (data structure):** a collection of data items in which no item appears twice.  
*Example:* Adding "red", "blue" and "red" to a set leaves only "red" and "blue".

**settled cash:** money in an account that has actually been received, as opposed to money from a sale that is still on its way.  
*Example:* A person sells shares on Monday for $200. On Tuesday the trade settles, and the $200 becomes settled cash.

**Settled (milestone):** the final point in an order's life, when the money and the investment have changed hands.  
*Example:* A client bought 5 shares on Monday. On Tuesday the seller has the money and the client has the shares.

**settlement:** the step that completes a trade, when the buyer's money and the seller's asset actually change hands. It comes after the trade itself, which is when the buyer and seller are committed to the price. In the US, most securities, including stocks and bonds, settle one business day after the trade, which is called "T+1".  
*Example:* A person buys 10 shares on a Monday. The trade settles on Tuesday, when the money goes to the seller and the shares go to the buyer.  
*Other meaning:* In law, a settlement is an agreement that ends a dispute.

**settlement date:** the day on which the money and the investment must change hands. Compare *trade date*.  
*Example:* A share is bought on Friday, June 5. With no holidays, the settlement date is Monday, June 8.

**severity:** how much harm a problem causes. Compare *priority*.  
*Example:* An app that loses a customer's payment has a problem of high severity, even if it happens rarely.

**share:** one unit of ownership in a company. A person who holds a share owns a small part of that company.  
*Example:* A company is divided into 1,000 equal shares. A person who holds 10 of them owns 1% of the company.  
*Other meaning:* In computing, to share a file or folder is to let other people use it.

**shared responsibility model:** the division of security work between a cloud provider and its customer. The provider protects the buildings, equipment and basic services. The customer protects what they put there.  
*Example:* The provider locks the building. If the customer chooses a weak password, that is the customer's responsibility.

**shell:** a program that takes the commands a person types and has the operating system carry them out.  
*Example:* A person types `date`, and the shell runs the program that shows the date.

**shift left:** to do testing and security checks earlier in a project, when problems are easier and cheaper to fix.  
*Example:* A builder checks the plans for mistakes before pouring the concrete, and not after.

**short selling:** selling an investment that you have borrowed and do not own, hoping to buy it back later at a lower price.  
*Example:* A person borrows a share and sells it for $50. The price drops to $40, so they buy one back, return it and keep $10. If the price had risen to $60, they would have lost $10.

**side (order):** whether an order is to buy or to sell.  
*Example:* In "Sell 5 shares", the side is "sell".

**signal (Angular):** in Angular, a value that tells the parts of the screen that use it whenever it changes.  
*Example:* The number of items in a cart is a signal. When it goes from 2 to 3, the cart icon updates.  
*Other meaning:* In electronics, a signal is an electric current or wave that carries information.

**sign-off:** a recorded agreement that a piece of work is accepted.  
*Example:* The customer writes, "I approve this design," with their name and the date.

**smoke test:** a quick check that a program starts and does its most basic job, done before any detailed testing.  
*Example:* After an update, someone opens the site and signs in. If that fails, there is no point in testing the rest.

**snapshot:** a record of how something was at one moment.  
*Example:* A photo of a chessboard partway through a game lets the players set it up again later.

**snapshot (database):** a saved copy of a whole database as it was at one moment, which can be used to restore it.  
*Example:* A team takes a snapshot before a risky change. When the change goes wrong, it restores the copy.

**Snowflake:** a cloud product for storing large amounts of data and studying it.  
*Example:* A chain of stores keeps ten years of sales in Snowflake and runs its yearly reports there.

**SOAP (Simple Object Access Protocol):** a set of rules for exchanging messages between programs. The messages are written in XML (a text format in which each piece of data sits between named tags). Many large companies still use SOAP in their older systems.  
*Example:* A travel agency's system sends a SOAP message to an airline's system to ask for a fare.

**software engineer:** a person who designs, builds and looks after computer programs, and makes sure that they keep working for the people who use them.  
*Example:* A software engineer builds the page where patients book an appointment, and fixes it when a booking goes missing.

**software quality:** how well a program does what it should, including whether it is correct, reliable, secure, easy to use and easy to change.  
*Example:* An app that gives right answers but crashes every day does not have good software quality.

**SOLID:** five principles for designing object-oriented programs that are easy to change: Single responsibility, Open/closed, Liskov substitution, Interface segregation and Dependency inversion.  
*Example:* The first one says that a class should have only one job. A class that both works out a bill and prints it should be split in two.

**SonarQube:** a tool that reads source code and reports likely mistakes, security weaknesses and code that is hard to maintain.  
*Example:* It reports that the same 20 lines appear in three files.

**source code:** the instructions that a programmer writes in a programming language, before they are converted into a form that the computer can run.  
*Example:* `print("Hello")` is one line of source code.

**SPA (single-page application):** a website that loads one page and then changes what is on it as the person uses it, without loading new pages.  
*Example:* In a web-based email program, clicking on a message shows it at once, and the page does not reload.  
*Other meaning:* A single-page website is different: it is a site whose content is all on one long page.

**spike:** a short piece of research, with a time limit, done to answer a question before the real work is planned.  
*Example:* Nobody knows whether a map can be shown without an internet connection. One person spends a day finding out.

**spooling:** saving work for a slow device in a waiting area, so that the computer can get on with other things.  
*Example:* A person prints 50 pages and goes on typing. The pages wait in storage and go to the printer one by one.

**spread (bid-ask spread):** the difference between the highest price any buyer is offering for something (the bid) and the lowest price any seller will accept for it (the ask).  
*Example:* The highest bid for a share is $10.00 and the lowest ask is $10.05. The spread is $0.05.

**Spring Boot:** a set of ready-made code that makes it quick to create web applications and services in Java. It builds on a framework called Spring.  
*Example:* With a few lines of code, a programmer creates a Java program that answers web requests.

**sprint:** a short, fixed period, often two weeks, in which a team completes a chosen amount of work.  
*Example:* A team chooses five tasks on Monday and finishes them by the Friday of the following week.  
*Other meaning:* In sport, a sprint is a short race run at full speed.

**sprint goal:** one sentence that says what a team wants to achieve in a sprint, and why it matters.  
*Example:* "Members can renew a book on their phones, so that fewer of them pay late fees."

**sprint planning:** a meeting at the start of a sprint where a team agrees what it wants to achieve and chooses the work to do.  
*Example:* On Monday morning, a team agrees to fix the search page this week, and picks the four tasks that it will take.

**sprint review:** a meeting at the end of a sprint where the team shows what it has finished and asks for comments.  
*Example:* The team shows a new search page to three customers, who ask for larger text.

**SQL (Structured Query Language):** the language used to look up and change data in databases made of linked tables.  
*Example:* `SELECT name FROM members WHERE city = 'Boston'` lists the names of members who live in Boston.

**SRE (Site Reliability Engineering):** using software engineering methods to keep systems running reliably.  
*Example:* An SRE team writes a program that notices a full disk and clears it before anything stops.

**SSH (Secure Shell):** a way to sign in to another computer over a network and give it commands, with everything encrypted.  
*Example:* From a laptop at home, a person types `ssh ana@server1` and can then control a computer at the office.

**SSRF (server-side request forgery):** an attack that tricks a server into sending a request that the attacker could not send directly.  
*Example:* A site asks for the address of a photo. The attacker gives the address of a private system, and the server opens it for them.

**stack:** a way of storing items in which the last one added is the first one taken off.  
*Example:* In a pile of plates, the last plate put on top is the first one used.

**stack trace:** a list, shown when a program fails, of the functions that were running at that moment and which one called which.  
*Example:* The top line reads "Error in `roundUp`, line 12", and the next reads "called from `addTax`, line 40".

**staging (environment):** a setup of a system that is as close as possible to the one real users have. A new version is checked there last, before it is released.  
*Example:* A store tries its new checkout page in staging on Monday. It works, so customers get it on Tuesday.  
*Other meaning:* In Git, staging a file means marking it to be included in the next commit.

**staging area (Git):** the place where Git lists the changes that will go into your next commit (a saved set of changes). You choose which changes to put there.  
*Example:* A writer has changed two chapters but finished only one. The writer adds the finished chapter to the staging area, and commits only that one.

**staging table:** a database table where newly arrived data is put first, exactly as it came, so that it can be checked before it is used.  
*Example:* A supplier's price list is loaded into a staging table. Two rows with no price are removed before the real prices are updated.  
*Other meaning:* In Git, "staging" means marking changes to be included in the next commit.

**stakeholder demo:** a live showing of a product to the people who have an interest in it, to get their comments.  
*Example:* A team shows a new booking system to the hotel's manager and two receptionists.

**stakeholders:** the people or groups who are affected by a project or have an interest in how it turns out.  
*Example:* For a new playground, the stakeholders include parents, children, the neighbors and the city.

**stale:** describes information that is too old to rely on.  
*Example:* A price from 20 minutes ago may be stale, because the current price could be different.

**stand-up:** a short daily meeting in which each member of a team says what they did, what they will do next and whether anything is in their way.  
*Example:* "Yesterday I finished the registration form. Today I will test it. I am waiting for the new logo."

**state:** the information that describes how something is at a given moment. Compare *behavior*.  
*Example:* A lamp's state is "on" or "off".

**state diagram:** a drawing that shows the different states something can be in, and what makes it move from one to another.  
*Example:* A door is "open", "closed" or "locked". An arrow labeled "turn key" goes from "closed" to "locked".

**state model:** a description of all the states something can be in and the moves allowed between them. It is often shown as a state diagram.  
*Example:* A library book goes from "on shelf" to "on loan" and back. It cannot go from "lost" to "on loan".

**stateless:** describes a program that does not remember anything from one request to the next.  
*Example:* A calculator service is asked for 2 + 2 and then for 5 + 1. It treats each question as if it had never seen the person before.

**statement timeout:** a limit on how long a database command may run before it is stopped.  
*Example:* With a limit of 30 seconds, a badly written search cannot slow down the database for everyone all day.

**static analysis:** examining a program's code for problems without running it.  
*Example:* A tool points out that a value is calculated on line 12 and never used.

**status code (HTTP):** a three-digit number in a web server's answer that says what happened to the request.  
*Example:* 200 means that it worked. 404 means that the page was not found.

**stock:** ownership in a company, divided into units called shares.  
*Example:* A person who buys stock in an airline becomes a part owner of the airline.  
*Other meaning:* In a shop, stock is the goods that are available to sell.

**story points:** numbers that a team uses to compare the size of its tasks. They measure size and difficulty, not hours.  
*Example:* A task worth 6 points should be about twice as much work as one worth 3.

**string:** a type of data made up of a series of characters, such as letters, digits and spaces. This is also called "alphanumeric" data.  
*Example:* "Hello" and "221B Baker Street" are strings.

**stub:** a very simple stand-in for part of a system, used so that other parts can be built or tested before the real one is ready.  
*Example:* The real tax calculator is not finished. A stub that always answers "$5" takes its place for now.  
*Other meaning:* In everyday English, a stub is the short piece left after the rest has been used or torn off, such as a ticket stub.

**SUBMITTED:** the order status that means the client has sent the order and it has not been checked yet.  
*Example:* A client presses "Submit". For a moment the order is SUBMITTED, and then it is accepted or refused.

**subnet:** a smaller section of a network, with its own range of addresses.  
*Example:* An office puts its visitors' Wi-Fi in one subnet and its own computers in another.

**subprogram:** a set of instructions within a larger program that performs one task and can be used whenever it is needed.  
*Example:* A program that prints 100 invoices uses the same subprogram each time to work out the tax.

**subquery:** a database question placed inside another one. The outer question uses its answer.  
*Example:* "List the books that cost more than the average price." The average is found by a subquery.

**success measure:** a number, agreed in advance, that will show whether something has worked.  
*Example:* "By June, nine out of ten callers will be answered within one minute."

**sudo:** on Linux, a word typed before a command to run it with the powers of the administrator.  
*Example:* `sudo apt install tree` installs a program, which an ordinary user is not allowed to do.

**surrogate key:** an identifier that a database makes up for each row, with no meaning outside the database. Compare *business key*.  
*Example:* The third customer added gets the number 3, whatever their name or account number is.

**suspended account:** an account that has been temporarily stopped from being used in the normal way.  
*Example:* A bank suspends an account after a stolen card is reported. No payments can be made until it is checked.

**Swagger:** a set of tools for writing, viewing and trying out descriptions of APIs in the OpenAPI format.  
*Example:* A page made by Swagger lists every request an API accepts, with a "Try it out" button beside each one.

**swimlane:** a row or column in a process drawing that contains the steps done by one person or team.  
*Example:* In a drawing of a restaurant order, one lane is for the waiter and one is for the cook.

**symbol (trading):** a short code that identifies an investment.  
*Example:* `AAPL` is the symbol for the shares of Apple Inc.

**synchronous:** describes tasks where each one must finish before the next can start. Compare *asynchronous*.  
*Example:* A person on the phone asks a question and waits for the answer before asking the next one.

**syntax:** the rules for how instructions must be written in a programming language.  
*Example:* In Python, `print("Hello")` follows the syntax. `print "Hello` does not, and gives an error.

**system of record:** the one system whose version of some information is treated as correct when others disagree.  
*Example:* The payroll system says a person's salary is $50,000 and an old spreadsheet says $48,000. The payroll system is the system of record.

**systems analyst (SA):** a person who finds out what a business needs from its computer systems and describes it clearly enough for engineers to build.  
*Example:* A systems analyst watches how a clinic books appointments, and then writes down what the new booking system must do.

## T

**T+1:** shorthand for "one business day after the trade date". It says when a trade must be settled. In the US, it applies to most securities, including stocks, bonds and exchange-traded funds.  
*Example:* A share bought on a Thursday settles on Friday. A share bought on a Friday settles on Monday, if Monday is not a holiday.

**table (database):** a set of related information in a database, arranged in rows and columns. Each table usually holds one kind of thing.  
*Example:* A library's database has one table for members and another for books.

**tag (AWS):** a label that a customer attaches to something in Amazon Web Services, to help find it or see what it costs.  
*Example:* Everything for one project has the tag `Project: Museum`, so its cost can be added up.  
*Other meaning:* In HTML, a tag is a marker such as `<p>` that shows where a part of the page starts or ends.

**target group:** in Amazon Web Services, the set of servers or containers that a load balancer sends requests to.  
*Example:* Three copies of a program are in one target group. If one fails its health check, the other two get all the requests.

**task definition:** in Amazon Web Services, a description of how a container should be run, including which program it holds and how much memory it gets.  
*Example:* "Run version 12 of the shop program with 1 GB of memory."

**TDD (test-driven development):** a way of writing code in which the test is written first. Then just enough code is written to pass it, and then the code is tidied up.  
*Example:* A programmer writes a test that says `add(2, 3)` must give 5. It fails, because `add` does not exist yet, so they write `add`.

**team agreement:** a short document in which a team writes down how its members will work together.  
*Example:* "We meet at 9:15. We answer messages the same day. Two people review every change."

**teardown:** removing things that were set up for a temporary purpose, when they are no longer needed.  
*Example:* After a class, the rented computers are deleted so that nobody goes on paying for them.

**technical debt:** the extra work that builds up when code is written in a quick way now and will have to be put right later.  
*Example:* A team copies the same code into six pages to meet a deadline. Every later change takes six times as long.

**template (Angular):** the part of an Angular component that says what appears on the screen. It is written in HTML with some additions.  
*Example:* `<p>Hello, {{ name }}</p>` shows "Hello, Ana" when the name is Ana.  
*Other meaning:* More generally, a template is a pattern or model that is used again and again to make similar things.

**terminal:** a window in which a person types commands to a computer and reads the replies.  
*Example:* A person opens a terminal, types `date` and sees today's date.  
*Other meaning:* In hardware, a terminal is a display and keyboard connected to a computer somewhere else.

**terminal state:** a state that nothing can move on from.  
*Example:* For a letter, "delivered" is a terminal state. "In transit" is not.

**Terraform:** a tool that creates computers, networks and other cloud resources from a text file that describes them.  
*Example:* A file asks for two servers. Terraform creates them, and later deletes them when the file is changed.

**test case:** the written instructions for one check: what to do, what data to use and what should happen.  
*Example:* "Enter the wrong password three times. The account should be locked."

**test charter:** a short statement of what an exploratory testing session will look into.  
*Example:* "Spend 45 minutes trying to break the checkout page with unusual addresses."

**test coverage:** how much of what should be tested is tested by a set of tests. It is often given as a percentage.  
*Example:* A website has 10 requirements, and the tests check 8 of them. The test coverage is 80%.

**test data:** the information used to carry out tests.  
*Example:* To test a birthday email, a tester needs one customer whose birthday is today and one whose birthday is not.

**test double:** any pretend version of a part of a system that is used in a test in place of the real one. Mocks and stubs are kinds of test double.  
*Example:* Like a stunt double in a movie, it stands in for the real thing.

**test (environment):** a separate setup of a system where it is tested, so that mistakes do not affect real users.  
*Example:* A tester places 100 pretend orders in the test environment. No goods are sent.

**test outcome:** the recorded result of a test, such as pass, fail or blocked (could not be run).  
*Example:* "Test 12: fail. The account was not locked after three attempts."

**test pack:** a collection of test cases that are used together.  
*Example:* The test pack for a sign-in page has 15 tests, from "correct password" to "account locked".

**test pyramid:** a guide to how many tests of each kind to have: many small, fast ones at the bottom, fewer that check parts together in the middle, and very few that test the whole system at the top.  
*Example:* A team has 500 unit tests, 60 integration tests and 8 end-to-end tests.

**test set:** in machine learning, the part of the data that is kept back and used to check how well a program has learned. Compare *training set*.  
*Example:* A program learns from 800 photos of cats and dogs, and is then tested on 200 that it has never seen.

**three lines of defense:** a way of dividing responsibility for risk in a business. The first line is the people who do the work. The second is the risk and compliance teams, who set rules and check. The third is the auditors, who check independently.  
*Example:* A bank clerk checks a customer's identity, the compliance team reviews how clerks do it, and an auditor examines the whole process.

**ticker:** a short code that identifies a company's shares on an exchange. It is also called a "ticker symbol".  
*Example:* `MSFT` is the ticker for the shares of Microsoft.

**time series:** data recorded in time order.  
*Example:* The temperature in one city at noon every day for a year is a time series.

**time zone:** a part of the world where all the clocks show the same time.  
*Example:* When it is 4 p.m. in New York, it is 1 p.m. in Los Angeles.

**TLS:** the set of rules used to encrypt data sent over the internet, so that nobody in between can read it. It stands for "Transport Layer Security", and it replaced an older system called SSL.  
*Example:* When a person signs in to their bank, TLS protects the password on its way there.

**to-be process:** the way a piece of work will be done after a planned change. Compare *as-is process*.  
*Example:* "The customer enters the order online, and it goes straight to the warehouse."

**topic catalog:** a list of all the topics in a messaging system, with what each one contains and who uses it.  
*Example:* "`van-positions`: one message per van every ten seconds. Sent by the vans, read by the map."

**topic (messaging):** a named stream of messages about one subject, which programs can send to and read from.  
*Example:* A delivery company's vans send their positions to a topic named `van-positions`.

**total value:** what an account is worth altogether: its cash plus the market value of everything held in it.  
*Example:* An account has $300 in cash and shares worth $220. Its total value is $520.

**traceability:** being able to follow each requirement through to the design, the code and the tests that relate to it, and back again.  
*Example:* For the requirement "Members can renew online", a team can point to the page that does it and the three tests that check it.

**traceability matrix:** a table that shows which design, code or tests relate to each requirement.  
*Example:* The row for "Renew online" lists tests 14, 15 and 16. A row with no tests shows that something was missed.

**tradable:** describes an investment that can be bought and sold at the moment.  
*Example:* A company's shares are paused while it makes an important announcement. For an hour, they are not tradable.

**trade:** a completed purchase or sale of an investment. An order is the instruction, and the trade is the result.  
*Example:* A person orders 10 shares at 10:00. At 10:01 the trade takes place at $20 a share.  
*Other meaning:* In everyday English, a trade is also a skilled job, such as plumbing.

**trade date:** the day on which an order to buy or sell is carried out. Compare *settlement date*.  
*Example:* A person's order is filled on Monday and settles on Tuesday. Monday is the trade date.

**trade event:** a message announcing what happened to an order, sent so that other programs can react.  
*Example:* "Order 118 was filled: 10 shares at $20." One program updates the client's holdings, and another sends an email.

**trade record:** the saved details of one trade: what was bought or sold, how much, at what price and when.  
*Example:* "June 5, 10:01, bought 10 shares at $20.00, fee $1."

**trading hours:** the times when a market is open for buying and selling.  
*Example:* Regular trading hours on the main US stock exchanges are 9:30 a.m. to 4 p.m. Eastern Time on business days.

**trading rule:** a condition that an order must meet before it can be accepted.  
*Example:* "A client cannot sell more shares than they own."

**training set:** in machine learning, the data that a program learns from. Compare *test set*.  
*Example:* A program is shown 800 photos, each labeled "cat" or "dog", so that it can learn the difference.

**transaction (database):** a group of changes to a database that are treated as one. Either all of them are saved or none are.  
*Example:* Moving $50 between two accounts takes $50 off one and adds it to the other. Both changes are in one transaction.

**triage:** sorting problems by how serious they are, to decide what to deal with first.  
*Example:* A nurse in an emergency room sees that one patient has chest pain and another has a sore thumb, and sends the first one in right away.

**trunk-based development:** a way of working in which everyone combines small changes into one main version very often, at least once a day.  
*Example:* No one works separately for more than a day, so there are few conflicts to sort out.

**TypeScript:** a programming language that adds data types to JavaScript, so that many mistakes are found before the program runs.  
*Example:* If `age` is declared as a number, `age = "old"` is reported as an error at once.

## U

**UAT (user acceptance testing):** testing done by the people who will use a system, or who speak for them, to decide whether it meets their needs.  
*Example:* Before a hospital switches to a new booking system, five receptionists use it for a week with made-up patients.

**UI states:** all the different ways one screen can look, depending on what is happening.  
*Example:* A search page can be empty, loading, showing results, showing "nothing found" or showing an error.

**UI (user interface):** the parts of a program that a person sees and uses, such as screens, buttons and menus.  
*Example:* The play button and the volume slider are part of a music app's UI.

**unit test:** a test of one small piece of code on its own.  
*Example:* A test checks that a function named `isWeekend` gives "true" for Saturday and "false" for Tuesday.

**unrealized:** describes a profit or loss on something that has not been sold yet. It changes whenever the price changes. Compare *realized*.  
*Example:* A share bought for $20 is now worth $25. The $5 profit is unrealized, and will disappear if the price goes back to $20.

**upsert:** a database action that updates a row if it already exists, and adds it if it does not. The word combines "update" and "insert".  
*Example:* A new price arrives for item 42. If item 42 is in the table, its price is changed. If not, a row is added.

**upstream:** describes a system that supplies data to another one. Compare *downstream*.  
*Example:* A news website shows readings from a weather station. The station is upstream of the website.

**URL:** the address of a page or file on the web. It stands for "Uniform Resource Locator".  
*Example:* `https://www.example.com/recipes`

**usability testing:** watching real users try to do real tasks with a product, to see what they find easy or hard.  
*Example:* Five people are asked to change their password. Three cannot find the right page.

**use case:** a description of how someone uses a system to reach one goal, step by step.  
*Example:* "Borrow a book: 1. The member shows a card. 2. The system checks the card. 3. The clerk scans the book."

**use case specification:** the full written form of a use case. It includes who is involved, what must be true at the start, the normal steps, and what happens when something goes wrong.  
*Example:* For "Borrow a book", it also says what happens if the member already has six books.

**user:** a person who uses a computer, program or other product.  
*Example:* Everyone who opens a weather app on their phone is a user of that app.

**user enumeration:** finding out which user names exist on a site by watching how it answers wrong sign-in attempts.  
*Example:* A site says "Unknown user" for some names and "Wrong password" for others, which tells an attacker which names are real.

**user story:** a short description of something a user needs, written from the user's point of view.  
*Example:* "As a library member, I want to renew a book online, so that I do not have to visit the library."

**user-centered design:** designing something around the people who will use it, by involving them all the way through.  
*Example:* The makers of a new wheelchair talk to wheelchair users first, and have them try each version.

**UUID:** a long identifier, generated by a computer, that is almost certain never to be repeated anywhere. It stands for "Universally Unique Identifier".  
*Example:* `3f2b8c1e-9d47-4a6b-8e21-5c0f7a9b6d34`

## V

**Validated (milestone):** the point in an order's life when it has been checked against the rules.  
*Example:* An order to sell 5 shares is checked: the client owns at least 5, and the account is active.

**validation gate:** a point in a data process where bad data is stopped from going any further.  
*Example:* A file of 1,000 sales arrives. The 5 with no price are stopped at the gate, and the rest go through.

**validation (input):** checking that data is complete and sensible before using it.  
*Example:* A form will not accept "February 30" as a date.

**validation rule (data):** a condition that a piece of data must meet to be accepted.  
*Example:* "The return date must not be earlier than the loan date."

**validation (testing):** checking that a product is the right one, meaning that it does what the users actually need. Compare *verification*.  
*Example:* A bridge is built exactly to plan, but it is in a place nobody wants to cross. It fails validation.

**valuation:** working out what something is worth at a certain time.  
*Example:* A person's 10 shares are valued at the price at the end of the day: 10 times $22, or $220.

**value:** a piece of data in a computer program, as opposed to the name it is stored under.  
*Example:* In `age = 42`, the name is `age` and the value is 42.

**variable:** a named piece of data in a computer program, whose value can change while the program runs.  
*Example:* A program that counts visitors to a museum could keep the count in a variable named `visitorCount`. Each time someone walks in, the program adds 1 to it.

**venue (trading):** any place or system where trades are carried out.  
*Example:* The New York Stock Exchange is one venue. The same share may also be traded on others.

**verification:** checking that a product was built correctly, meaning that it matches its specification. Compare *validation (testing)*.  
*Example:* The plan says that a door must be 90 cm wide. Someone measures it.

**version control:** keeping track of every version of a set of files, so that you can see what changed and go back if you need to.  
*Example:* A writer can see how a chapter looked in March and bring back a paragraph that was deleted in April.

**version (optimistic lock):** a number stored with a piece of data that goes up each time the data is changed. A program checks it before saving, so that two people do not overwrite each other's work.  
*Example:* Two people open version 5 of a page. The first saves it as version 6. The second is told that the page has changed.

**versioning (API):** giving each version of an API a number, so that a new version can be added without breaking programs that use the old one.  
*Example:* Old apps go on using `/v1/books` while new ones use `/v2/books`.

**virtual machine (VM):** a computer that exists as software inside another computer. It has its own operating system and behaves like a separate machine.  
*Example:* A person with a Windows laptop runs a Linux virtual machine in a window.

**Vitest:** a tool for writing and running automatic tests of JavaScript and TypeScript code.  
*Example:* A Vitest test checks that `formatPrice(5)` gives "$5.00".

**VPC (Virtual Private Cloud):** a customer's own private network inside Amazon Web Services, separate from those of other customers.  
*Example:* A company puts its web server and database in a VPC, and allows visitors to reach only the web server.

**VS Code:** a free program from Microsoft for writing and editing code. Its full name is "Visual Studio Code".  
*Example:* A programmer opens a folder in VS Code, edits a file and runs it.

## W

**watchlist:** a list of investments that a person wants to keep an eye on, whether or not they own them.  
*Example:* A person adds three companies to their watchlist to follow their prices before deciding whether to buy.

**ways of working:** another name for a *team agreement*.

**WCAG (Web Content Accessibility Guidelines):** an international set of standards for making websites usable by people with disabilities. Each requirement has a level: A, AA or AAA.  
*Example:* One requirement is that text must stand out clearly from its background.

**web API:** an API that programs use over the web, by sending requests to web addresses.  
*Example:* A travel app asks `https://weather.example.com/boston` and gets back today's forecast.

**webhook:** a way for one system to notify another as soon as something happens, by sending a message to a web address that was given in advance.  
*Example:* A shop gives its payment company an address. Each time a payment goes through, the company sends a message there.

**window function:** in SQL (the language used to work with databases), a function that makes a calculation across a group of related rows and still keeps every row.  
*Example:* Each sale is listed with the total for its month beside it.

**wireframe:** a simple drawing of a screen that shows where things go, without colors or finished design.  
*Example:* A sketch shows a box for the logo, a line for the search bar and three squares for pictures.

**withdrawal:** money taken out of an account.  
*Example:* A person moves $200 from their brokerage account to their bank. That is a withdrawal of $200.

**workflow:** the series of steps, in order, by which a piece of work gets done.  
*Example:* An article is written, edited, approved and published.

**working folder:** the folder that a person or program is using at the moment. It is also called the "working directory" or "current directory".  
*Example:* A person in the folder `recipes` can type `soup.txt` without giving the full path.

**working order:** an order that is active but has not been filled yet.  
*Example:* A person has offered to buy a share at $50. Until the price drops to $50, the order is still working.

**World Wide Web:** the collection of linked pages and sites that people open in a web browser. It is one of the things that uses the internet, and is not the same as the internet.  
*Example:* Reading an online encyclopedia is using the web. A video call on a phone app uses the internet but not necessarily the web.

**write (permission):** permission to change a file or delete what is in it.  
*Example:* Three people can read a price list, but only the manager has write permission.

**WSDL (Web Services Description Language):** a format for describing a SOAP web service: what it can do, what messages it accepts and where to send them.  
*Example:* A programmer reads an airline's WSDL file to find out how to ask for a fare.

## X

**XML:** a text format for storing and exchanging data, in which each piece of data sits between named tags. It stands for "Extensible Markup Language".  
*Example:* `<recipe><title>Soup</title><minutes>20</minutes></recipe>`

## Y

**YAML:** a text format for settings and other structured data. It uses indentation (spaces at the start of a line) to show what belongs to what.  
*Example:* A line that says `oven:` is followed by an indented line that says `temperature: 180`.

## Z

**zero trust:** a security approach in which nothing is trusted just because it is inside the network. Every request has to prove who it is from.  
*Example:* In an office building with zero trust, every room asks for a badge, not just the front door.

**zero-downtime deployment:** releasing a new version of a program without any time when users cannot use it.  
*Example:* A shop updates its website at noon, and shoppers can go on buying the whole time.
