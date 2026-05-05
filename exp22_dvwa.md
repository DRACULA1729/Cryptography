# Experiment 22 — DVWA (Damn Vulnerable Web Application)

⚠️ DVWA is intentionally insecure. **Run only inside an isolated VM**, never on a host with internet exposure.

## Option A — Docker (fastest)

```bash
docker run --rm -d -p 8080:80 --name dvwa vulnerables/web-dvwa
# wait ~5 seconds, then browse to http://127.0.0.1:8080
```

Login: `admin` / `password`. Click **Create / Reset Database**, then log back in.

In **DVWA Security**, set level to **Low**.

To stop:
```bash
docker stop dvwa
```

## Option B — LAMP install on Ubuntu/Kali

```bash
sudo apt update
sudo apt install -y apache2 mariadb-server php php-mysqli php-gd \
                    libapache2-mod-php git

sudo systemctl enable --now apache2 mariadb

# 1. MySQL
sudo mysql <<'SQL'
CREATE DATABASE dvwa;
CREATE USER 'dvwa'@'localhost' IDENTIFIED BY 'p@ssw0rd';
GRANT ALL ON dvwa.* TO 'dvwa'@'localhost';
FLUSH PRIVILEGES;
SQL

# 2. DVWA source
sudo git clone https://github.com/digininja/DVWA.git /var/www/html/dvwa
sudo chown -R www-data:www-data /var/www/html/dvwa
sudo cp /var/www/html/dvwa/config/config.inc.php.dist \
        /var/www/html/dvwa/config/config.inc.php

# 3. Edit config
sudo sed -i \
   -e "s/p@ssw0rd/p@ssw0rd/" \
   -e "s/'db_user' ] = '.*'/'db_user' ] = 'dvwa'/" \
   -e "s/'db_password' ] = '.*'/'db_password' ] = 'p@ssw0rd'/" \
   /var/www/html/dvwa/config/config.inc.php

# 4. PHP settings — required by DVWA
sudo sed -i 's/^allow_url_include.*/allow_url_include = On/' /etc/php/*/apache2/php.ini
sudo sed -i 's/^allow_url_fopen.*/allow_url_fopen = On/'    /etc/php/*/apache2/php.ini

sudo systemctl restart apache2
```

Browse to <http://127.0.0.1/dvwa/setup.php> → **Create / Reset Database** → log in `admin / password`.

## Tour of DVWA modules
| Module                  | What you'll exploit                                       |
|-------------------------|-----------------------------------------------------------|
| Brute Force             | login form without rate limit                             |
| Command Injection       | `; ls`, `&& whoami` in ping form                          |
| CSRF                    | force user to change their password silently              |
| File Inclusion          | LFI/RFI via `?page=`                                      |
| File Upload             | upload PHP shell (Low) → `/hackable/uploads/shell.php`    |
| **SQL Injection**       | covered in Experiment 23                                  |
| SQLi Blind              | boolean / time based                                      |
| **XSS Reflected**       | covered in Experiment 24                                  |
| XSS Stored              | persistent — guestbook                                    |
| XSS DOM                 | client-side fragment manipulation                         |
| Weak Session IDs        | predict / replay session token                            |

## Difficulty levels
DVWA exposes the same modules at **Low / Medium / High / Impossible**. Compare the source code at each level (View Source button) to see which mitigations the developer added — input validation, prepared statements, output encoding, anti-CSRF tokens, content-type checks, etc. The **Impossible** level is a clean reference implementation.
