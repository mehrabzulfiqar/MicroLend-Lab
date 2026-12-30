# MicroLend Lab – Backup and Rollback

## Create a Snapshot
Stop the Flask application with Ctrl+C, then run:

    mkdir -p snapshots
    cp instance/microlend.db snapshots/microlend-before-testing.db

## Restore a Snapshot
Stop the application, then run:

    cp snapshots/microlend-before-testing.db instance/microlend.db

Restart the application:

    ./run.sh

## Safety
- Snapshots are stored locally and are not uploaded to GitHub.
- The database contains artificially generated lab data.
- These instructions apply only to the local MicroLend lab.
