let All_song = [
    {
        name: "Make Me Move",
        path: "/static/music/1.mp3",
        img: "/static/images/1.jpg",
        singer: "NoCopyrightSounds [NCS]"
      },
      {
        name: "Beauz & Jvna - Crazy",
        path: "/static/music/2.mp3",
        img: "/static/images/2.jpg",
        singer: "NoCopyrightSounds"
      },
    {
      name: "Skydive -Loxbeats",
      path: "static/music/3.mp3",
      img: "/static/images/3.jpg",
      singer: "Audio Library"
    },
    {
      name: "Shahed -Indian Fusion",
      path: "static/music/4.mp3",
      img: "/static/images/4.jpg",
      singer: "imshahed"
    },
    {
      name: "Syn Cole - Feel Good",
      path: "static/music/5.mp3",
      img: "/static/images/5.jpg",
      singer: "NoCopyrightSounds"
    },
    {
     name: "Yusuf Alev - Yoros",
     path: "static/music/6.mp3",
     img: "/static/images/6.jpg",
     singer: "Magic Free Release"
    }
 ];
 
 
 let tracks = document.querySelector('.tracks');
 
 for (let i = 0; i < All_song.length; i++) {
 
   let Html = ` <div class="song">
       <div class="img">
       <img src="${All_song[i].img}"/>
       </div>
       <div class="more">
       <audio src="${All_song[i].path}" id="music"></audio>
       <div class="song_info">
          <p id="title">${All_song[i].name}</p>
          <p>${All_song[i].singer}</p>
       </div>
       <button id="play_btn"><i class="fa fa-angle-right" aria-hidden="true"></i></button>
       </div>
     </div>`;
 
   tracks.insertAdjacentHTML("beforeend", Html);
 };
 
 
