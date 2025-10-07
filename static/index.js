const video_ele = document.getElementsByClassName("video_ele")[0]

let current_stream = null;
function streamer(){
    navigator.mediaDevices.getUserMedia({video: true, audio: false}).then((stream_)=>{
        console.log(stream_)
        let video_ = current_stream = stream_.getVideoTracks()[0];
        let chunks = []
        const recorder_ = new MediaRecorder(stream_);
        recorder_.ondataavailable = (async (eve)=>{
            let canvas = document.createElement("canvas");
            
            console.log(video_.getSettings(), video_.getSettings().width, video_.getSettings().height);
            let ctx = canvas.getContext("2d");
            ctx.drawImage(video_ele, 0, 0, canvas.width, canvas.height);
            canvas.toBlob(async (blob_)=>{
                console.log(blob_);
                let http_resp = await fetch("/stream_data", {method: "POST", body: blob_});
                console.log(await http_resp.text());
            }, "image/png", 0.9);
            // let stream_data = eve.data;
            // video_ele.src = URL.createObjectURL(stream_data);
            // video_ele.play();
            // let http_resp = await fetch("/stream_data", {method: "POST", body: stream_data});
            // console.log(await http_resp.text());
            // chunks.push(stream_data);
            // console.log(eve);
        })
        recorder_.start(1000);

        video_ele.srcObject = stream_;
        video_ele.play();

    });
}

function stop_stream(){
    if (current_stream){
        current_stream.stop();
        current_stream = null;
    }
}
document.getElementsByClassName("btn_begin")[0].onclick = streamer
document.getElementsByClassName("btn_stop")[0].onclick = stop_stream