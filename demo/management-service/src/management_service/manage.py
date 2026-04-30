import os
import sys

def main():
    """Run administrative tasks."""
    # Add 'src' to sys.path so 'management_service' and 'core' can be found
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.dirname(base_dir) # base_dir is src/management_service
    # Actually if manage.py is in src/management_service, then:
    # src_dir should be the 'src' directory.
    # __file__ is src/management_service/manage.py
    # os.path.dirname(__file__) is src/management_service
    # os.path.dirname(os.path.dirname(__file__)) is src
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'management_service.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
