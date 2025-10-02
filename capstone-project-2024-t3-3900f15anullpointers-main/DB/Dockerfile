# Use the official MySQL image
FROM mysql:latest

# Set environment variables for MySQL

#Root sever password 
ENV MYSQL_ROOT_PASSWORD=nullpointers
ENV MYSQL_DATABASE=npdb

# Copy the SQL file into the container
COPY ./initialise_db.sql /docker-entrypoint-initdb.d/



