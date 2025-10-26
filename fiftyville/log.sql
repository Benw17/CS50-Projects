-- Keep a log of any SQL queries you execute as you solve the mystery.

SELECT name, transcript FROM interviews;
-- Just checking what information comes with the file. Too much to scan through without futher accuracy.

SELECT * FROM crime_scene_reports WHERE month = 7 AND day = 28 AND street = 'Humphrey Street';
-- We can narrow down crime_scene_reports to the day, month and street of the theft.

SELECT name, transcript FROM interviews WHERE transcript LIKE '%Bakery%';
--The crime scene results told us that all 3 interview mentions the Bakery.
-- Returns information : Theif got into a car after the theft. Check Security Footage from the parking lot after the theft.
-- Theif was withdrawing money before Eugene arrived at Emmas Bakery. Check the time Eugene was at the bakery and look for ATM transactions around that time. KEYS : Leggett Street withdrawing money.
-- Raymond said "As the theif was leaving the bakery they called someone and talked for less than a minute, theif said he's leaving the next day and asking the person they called to buy the ticket."
-- Richard took a bite from his Pastry before it was stolen from him.
-- Ruth, Eugene, Raymond, Kiana.

SELECT * from bakery_security_logs WHERE year = 2024 AND month = 7 AND day = 28;
-- Checking to see the return values on the security logs from that day but we have no time.
-- I need to connect the ID's to check what time Euguene entered to get an estimated time.

SELECT name FROM people WHERE name = 'Ruth' OR name = 'Eugene' OR name = 'Raymond' OR name = 'Kiana' AND license_plate IN(SELECT license_plate FROM bakery_security_logs WHERE year = 2024 AND month = 7 AND day = 28);
-- Checking the license plates of the people who were eye witnesses to the crime so we can get an estimated time of the crime.
-- Need the time of these people's arrivals from the Bakery.

SELECT * FROM bakery_security_logs WHERE license_plate IN(SELECT license_plate FROM people WHERE name = 'Ruth' OR name = 'Eugene' OR name = 'Raymond' OR name = 'Kiana' OR name = 'Richard');
-- Trying to find the time of the theft but it appears none of the people who gave interviews drove to the Bakery on the day of the theft.

SELECT atm_location, transaction_type FROM atm_transactions;
-- Trying to find the location of the transaction for the following query.

SELECT * FROM atm_transactions WHERE year = 2024 AND day = 28 AND month = 7 AND atm_location = 'Leggett Street' AND transaction_type = 'withdraw';
-- Finding the account numbers of people who were withdrawing money from Leggett street on the day of the theft.

SELECT license_plate FROM people WHERE id IN(SELECT person_id FROM bank_accounts WHERE account_number IN(SELECT account_number FROM atm_transactions WHERE year = 2024 AND day = 28 AND month = 7 AND atm_location = 'Leggett Street' AND transaction_type = 'withdraw'));
-- The following people made withdrawals from the Leggett Street ATM: Kenny, Iman, Benista, Taylor, Brooke, Luca, Diana and Bruce.
-- Now I can match the people's license plates who made withdrawals there to those who arrived and exited at the Bakery.

SELECT name FROM people WHERE license_plate IN(SELECT license_plate FROM bakery_security_logs WHERE year = 2024 AND month = 7 AND day = 28 AND license_plate IN(SELECT license_plate FROM people WHERE id IN(SELECT person_id FROM bank_accounts WHERE account_number IN(SELECT account_number FROM atm_transactions WHERE year = 2024 AND day = 28 AND month = 7 AND atm_location = 'Leggett Street' AND transaction_type = 'withdraw'))));
-- This searches for people who made withdrawals from the ATM and attended the Bakery on the day of the theft.
-- Iman, Taylor, Luca, Diana and Bruce. (made withdrawls at leggett street and attended the Bakery the same day)
-- Now we should check the calls made from the day of theft to futher eliminate people.

SELECT name FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60);
-- People that made calls less than a minute on the day of the theft.
-- Kenny, Sofia, Benista, Taylor, Diana, Kelsey, Bruce, and Carina.
-- Therefor we can conclude that either Taylor or Diana or Bruce.
-- We can now check the receiver of the calls and match that against purchases of tickets the following day.

SELECT * FROM people WHERE phone_number IN(SELECT receiver FROM phone_calls WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60 AND caller IN(SELECT phone_number FROM people WHERE name = 'Diana' OR name = 'Taylor' OR name = 'Bruce'));
-- Return values : Taylor called James AND Angela;
-- Return values : Diana called Philip
-- Return values : Bruce called Robin
-- Now we need to check the other people to check who bought tickets the following day.

SELECT id FROM flights WHERE year = 2024 AND month = 7 AND day = 29 AND id IN(SELECT flight_id FROM passengers where passport_number IN(SELECT passport_number FROM people WHERE name = 'Diana' OR name = 'Taylor' OR name = 'Bruce'));
--Figure out which is the earliest flight the next day from FiftyVille

SELECT * FROM airports;
-- Get a list of the airports to find FiftyVille's ID.

SELECT id FROM flights WHERE origin_airport_id = 8 AND year = 2024 AND month = 7 AND day = 29 AND id IN(SELECT flight_id FROM passengers where passport_number IN(SELECT passport_number FROM people WHERE name = 'Diana' OR name = 'Taylor')) ORDER BY hour ASC, minute ASC;
-- The criminal boarded flight ID 36 as it was the earliest flight on the 29th.

SELECT destination_airport_id FROM flights WHERE id = 36;
-- destination_airport 4 is where the theif is fleeing to.

SELECT * from airports;
-- ID 4 LGA LaGuardia Aiport New York City.
-- Need to find out which one of the 3 were on board flight ID 36.

SELECT name FROM people WHERE passport_number IN(SELECT passport_number FROM passengers WHERE flight_id = 36 AND passport_number IN(SELECT passport_number FROM people WHERE name = 'Diana' OR name = 'Taylor' OR name = 'Bruce'));
-- Taylor and Bruce were both on that flight.
-- I could brute force this for the correct answer but let's solve this logically. :)

SELECT name FROM people WHERE id IN(SELECT person_id FROM bank_accounts WHERE account_number IN(SELECT account_number FROM atm_transactions WHERE year = 2024 AND month = 7 AND day = 29 AND account_number IN(SELECT account_number FROM bank_accounts WHERE person_id IN(SELECT id FROM people WHERE name = 'James' OR name = 'Angela' OR name = 'Robin'))));
-- Robin is the only person that was called who made a transaction on the 29th of July.

-- Leading me to beleive that Bruce is the criminal, Robin the Accomplice and the destination is New York City.
