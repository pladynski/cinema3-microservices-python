# Microservices Project Make File
# author: umer mansoor
# Movie, Booking, Showtimes and User services are hosted by Graftcode Gateway (gg),
# each in its own process. Start them a few seconds apart so they do not race
# on .graftcode/Binaries.zip in this directory.

VIRTUALENV = $(shell which virtualenv)

clean: shutdown
	rm -fr microservices.egg-info
	rm -fr venv

venv:
	$(VIRTUALENV) venv

install: clean venv
	. venv/bin/activate; python setup.py install
	. venv/bin/activate; python setup.py develop

launch: shutdown
	gg --runtime python --modules ./services/movies/ --port 5101 --httpPort 5111 &
	sleep 2
	gg --runtime python --modules ./services/showtimes/ --port 5102 --httpPort 5112 &
	sleep 2
	gg --runtime python --modules ./services/bookings/ --port 5103 --httpPort 5113 &
	sleep 2
	gg --runtime python --modules ./services/user/ --port 5100 --httpPort 5110 &

shutdown:
	-ps -ef | grep "services/movies/" | grep -v grep | awk '{print $$2}' | xargs -r kill
	-ps -ef | grep "services/showtimes/" | grep -v grep | awk '{print $$2}' | xargs -r kill
	-ps -ef | grep "services/bookings/" | grep -v grep | awk '{print $$2}' | xargs -r kill
	-ps -ef | grep "services/user/" | grep -v grep | awk '{print $$2}' | xargs -r kill
