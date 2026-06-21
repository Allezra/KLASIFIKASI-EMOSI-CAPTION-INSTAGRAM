let chart;

async function predictEmotion(){

    const caption =
    document.getElementById("caption").value;

    const response =
    await fetch("/predict",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            caption
        })
    });

    const data =
    await response.json();

    document
    .getElementById("dashboard")
    .classList.remove("hidden");

    document
    .getElementById("emotion")
    .innerText =
    data.emotion;

    document
    .getElementById("confidence")
    .innerText =
    "Confidence: " +
    data.confidence + "%";

    document
    .getElementById("engagement")
    .innerText =
    data.engagement;

    document
    .getElementById("wordCount")
    .innerText =
    data.word_count;

    document
    .getElementById("charCount")
    .innerText =
    data.caption_length;

    document
    .getElementById("hashtagCount")
    .innerText =
    data.hashtag_count;

    document
    .getElementById("mentionCount")
    .innerText =
    data.mention_count;

    const ctx =
    document
    .getElementById("emotionChart");

    if(chart){

        chart.destroy();
    }

    chart = new Chart(ctx,{

        type:'bar',

        data:{

            labels:[
                'Bahagia',
                'Sedih',
                'Marah',
                'Netral'
            ],

            datasets:[{

                label:'Probabilitas (%)',

                data:[
                    data.scores.Bahagia,
                    data.scores.Sedih,
                    data.scores.Marah,
                    data.scores.Netral
                ]
            }]
        },

        options:{

            responsive:true,

            scales:{

                y:{
                    beginAtZero:true,
                    max:100
                }
            }
        }
    });
}