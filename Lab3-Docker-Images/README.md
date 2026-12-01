\# Лабораторна робота №3 — Робота з Docker Image



\## Мета роботи



Створення власних Docker-образів, робота з Dockerfile, версіонування та публікація образів у Docker Hub.



\## Створені образи



| Образ | Версія | Порт Windows |

|---|---|---|

| Nginx | 1.0 | 8080 |

| Flask | 1.0 | 5000 |

| Flask | 2.0 | 5001 |

| Node.js | 1.0 | 3300 |

| Node.js | 2.0 | 3301 |



\## Docker Hub



\- https://hub.docker.com/r/lukichova/my-nginx

\- https://hub.docker.com/r/lukichova/myflaskapp

\- https://hub.docker.com/r/lukichova/mynodeapp



\## Запуск середовища



```bash

vagrant up --provider=virtualbox

vagrant ssh

```



\## Завантаження образів



```bash

docker pull lukichova/my-nginx:1.0

docker pull lukichova/myflaskapp:1.0

docker pull lukichova/myflaskapp:2.0

docker pull lukichova/mynodeapp:1.0

docker pull lukichova/mynodeapp:2.0

```



\## Результат



Створено кастомізовані Docker-образи для Nginx, Flask та Node.js. Досліджено версіонування образів, змінні середовища, шари образів та публікацію в Docker Hub.

