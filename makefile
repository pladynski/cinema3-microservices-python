# Microservices Project Make File
# author: umer mansoor

VIRTUALENV = $(shell which virtualenv)

clean: shutdown
	rm -fr microservices.egg-info
	rm -fr venv

venv:
	$(VIRTUALENV) venv

install: clean venv
	. venv/bin/activate; python setup.py install
	. venv/bin/activate; python setup.py develop

launch: venv shutdown
	. venv/bin/activate; gg --runtime python --modules ./services/movies/ --port 5101 --httpPort 5111 &
	. venv/bin/activate; python  services/showtimes.py &
	. venv/bin/activate; gg --runtime python --modules ./services/bookings/ --port 5103 --httpPort 5113 &
	. venv/bin/activate; python  services/user.py &

shutdown:
	ps -ef | grep "services/movies/" | grep -v grep | awk '{print $$2}' | xargs kill  
	ps -ef | grep "services/showtimes.py" | grep -v grep | awk '{print $$2}' | xargs kill  
	ps -ef | grep "services/bookings/" | grep -v grep | awk '{print $$2}' | xargs kill  
	ps -ef | grep "services/user.py" | grep -v grep | awk '{print $$2}' | xargs kill  

