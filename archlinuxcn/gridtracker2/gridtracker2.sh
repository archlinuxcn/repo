#!/bin/sh -eu

export NODE_ENV=production
exec /usr/bin/electron /usr/lib/gridtracker2/resources/app.asar "$@"
