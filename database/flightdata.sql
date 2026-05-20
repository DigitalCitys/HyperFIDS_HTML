CREATE DATABASE flightdata

       CREATE TABLE flights
       (
           id INT PRIMARY KEY,
           flight varchar(256),
           airline varchar(256),
           arrivingfrom varchar(256),
           scheduledarrival varchar(256),
           status varchar(256),
       );

        INSERT INTO flights(flight, airline, arrivingfrom, scheduledarrival, status)
        VALUES ("KK 1335", "Atlas Global", Beirut, "8:40", "LANDED");

        SELECT * FROM flights;