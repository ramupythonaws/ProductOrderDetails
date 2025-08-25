# FastAPI Project


# docker commands to run mysql database

docker run -d --name mysql-container -e TZ=UTC -e TZ=UTC -e MYSQL_ROOT_PASSWORD=rootpassword -e MYSQL_USER=rdara -e MYSQL_PASSWORD=mypassword -e MYSQL_DATABASE=classicmodels -p 3306:3306  -v /home/rudra/empdb:/empdb ubuntu/mysql:8.0-22.04_beta