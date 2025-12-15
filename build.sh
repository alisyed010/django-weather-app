# #!/usr/bin/env bash

# pip install -r requirements.txt
# python manage.py collectstatic --noinput

#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
