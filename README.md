# Практическая работа №6: Мониторинг и логирование в DevOps


## Структура проекта
- `app.py` — Flask приложение с логированием (INFO/ERROR) и метриками Prometheus (`/metrics`)
- `Dockerfile`
- `docker-compose.yml` — стек: flask-app + loki + promtail + prometheus + grafana
- `prometheus.yml` — конфиг сбора метрик
- `loki-config.yml` — конфиг Loki
- `promtail-config.yml` — агент, который читает логи из файла и отправляет в Loki
- `grafana/provisioning/...` — автоматическое добавление Prometheus и Loki как Data Sources

## Запуск

1. Убедись, что Docker Desktop запущен.

2. В папке проекта:
   ```powershell
   docker compose up -d --build
   ```

3. Проверь:
   - Приложение: http://localhost:5000
   - Метрики: http://localhost:5000/metrics
   - Prometheus: http://localhost:9090 (Targets)
   - Grafana: http://localhost:3000 (admin / admin)
   - Loki: http://localhost:3100 (готов к запросам)

4. Остановить:
   ```powershell
   docker compose down
   ```
   (или `docker compose down -v` чтобы удалить volumes с данными)
