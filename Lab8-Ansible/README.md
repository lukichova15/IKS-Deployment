# Лабораторна робота №8 — Ansible

## Мета роботи

Вивчення інструменту автоматизації Ansible, керування конфігураціями серверів та автоматизоване розгортання вебінфраструктури.

## Використані технології

- Ubuntu 24.04
- Oracle VirtualBox
- Vagrant
- Ansible
- SSH
- YAML
- Jinja2
- Nginx
- Apache2

## Архітектура

| Машина | IP-адреса | Призначення |
|---|---|---|
| control | 192.168.56.10 | Керуюча машина Ansible |
| lb01 | 192.168.56.11 | Nginx Load Balancer |
| app01 | 192.168.56.12 | Apache Web Server 1 |
| app02 | 192.168.56.13 | Apache Web Server 2 |

## Структура проєкту

- ansible.cfg — конфігурація Ansible.
- development.txt — Inventory.
- site.yml — загальний Playbook розгортання.
- playbooks/list.yml — виконання команд на машинах.
- playbooks/webserver.yml — встановлення та налаштування Apache.
- playbooks/loadbalancer.yml — встановлення та налаштування Nginx.
- playbooks/templates/nginx.conf.j2 — шаблон конфігурації балансувальника.

## Запуск

Перед запуском необхідно створити віртуальні машини, встановити Ansible на керуючій машині та налаштувати SSH-ключі відповідно до Inventory.

Перевірка доступності машин:

`ansible all -m ping`

Автоматизоване розгортання інфраструктури:

`ansible-playbook site.yml`

Перевірка балансувальника:

`curl http://192.168.56.11`

Вебінтерфейс у Windows:

http://localhost:8082

## Результат

Проєкт забезпечує автоматизоване розгортання двох вебсерверів Apache та балансувальника Nginx з алгоритмом Round Robin. Конфігурація серверів здійснюється за допомогою Ansible Playbooks та шаблонів Jinja2.
