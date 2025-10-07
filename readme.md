## Simple HTTP Server & MediaStream API example
Created a very basic HTTP server which can handle `GET` and `POST` requests as well as it can serve static files `(HTML, CSS, JS)`.

Used `MediaStream` API with `MediaDevices().getUserMedia()` to constructor which helps in reading camera of the user who is currently available at the web page.

Then loading the recorded images in a *video tag* and the *video tag* is then being written into a *canvas* which is then converted to *Blob* and sent to the *HTTP server.*

### Technologies used
1. python
    * http and os modules. 
2. HTML, CSS, JS
    * MediaStream API

### Advantage
* No extrnal library is required.
* Very low level HTTP server.