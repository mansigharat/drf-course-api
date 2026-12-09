workflow of JWT

Access = it give access for few minutes
Refresh = when old key expried you get new key 

client = token(access : none, refresh : none)
post method calls api/token (username and password)

django server = checking the password

django server = password is right , token created
200 OK access+refresh

client = access : saved , refresh:saved

client = Get/ user-orders

server= reading the token, token is valid, User:testuser
200OK,  testuser's orders

Some minutes later the access token expires, and 
the server refuses it. This is on purpose, for safety.

The client sends the refresh token. 
It is only used for this one job.

: The client gets a fresh access token and retries the request. You never typed your password again.