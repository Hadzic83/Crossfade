# Crossfade

Copyright &copy; 2026 [Orobas](https://www.orobas.com.au).

Use this application to get AI support for your Fade In scripts. This is run entirely offline on your own device - no information is sent externally for any purpose.

> Note: the performance of this application will depend greatly on the specifications of the device on which it is run.

## Running the Application

Run the main file:

```shell
python crossfade
```

You may also run the following to see additional information (only recommended if planning on debugging code):

```shell
python crossfade debug
```

The first time you run it, the AI model will be downloaded:

```
Download Progress: 67%
```

You will see the following options:

```
1. General Query
2. Scene Feedback
3. Finish Scene
4. Extend Scene
5. Shorten Scene
6. Exit
Select an option:
```

Below is a description of what these options do:

1. General Query - type a completely custom query.
1. Scene Feedback - provide feedback on a selected scene.
1. Finish Scene - help finishing a scene.
1. Extend Scene - suggestions on how to make a scene longer.
1. Shorten Scene - suggestions on how to make a scene shorter.
1. Exit - shuts down the running AI model.

An example interaction:

```
1. General Query
2. Scene Feedback
3. Finish Scene
4. Extend Scene
5. Shorten Scene
6. Exit
Select an option: 3
Fade In Script Path: /home/orobas/Documents/Frasier_s01e01.fadein
Please wait...
1. A black screen with the words "The Job" appears. A man (V.O.) introduces himself as a long-time listener, first-time caller, and explains that his problem started when...
2. A cab driver listens to a woman's voice on the radio, where she describes feeling disconnected from her partner, comparing their relationship to living with a stranger.
3. A frazzled housewife tends to a screaming infant in a highchair while the radio plays in the background. A man's voiceover expresses his uncertainty about what constitutes a normal childhood.
4. A man jogging in a park listens to his Walkman while another woman (V.O.) expresses regret and apologizes, prompting him to roll his eyes.
5. A woman, speaking with a thick Middle Eastern accent, argues with Dr. Crane at a newsstand, claiming she's a human being and deserves help, as she's being treated like a dog.
6. Frasier is on the phone with a caller, Bob, who is trying to justify his invasive behavior in his relationship. Frasier firmly tells Bob that his actions led to the relationship's demise. After ending the call, Frasier asks Roz if they have time for another caller. Roz confirms they have a caller named Russell from Kirkland, who is feeling depressed and has been for seven to eight years.
Select an option: 6
Please wait...
Target Minutes: 2
Scene Objective: Frasier should have a conversation with Russell over the phone that demonstrates his skills as a radio psychologist.
Please wait...
To wrap up this scene, consider the following suggestions:

1.  Continue the conversation between Frasier and Russell, exploring the root causes of Russell's depression and offering insightful advice.
2.  Introduce a humorous element, such as Frasier's witty remarks or a clever analogy, to lighten the mood and showcase his radio personality.
3.  As the conversation progresses, Frasier could delve deeper into Russell's life, asking questions that reveal his struggles and insecurities.
4.  To add a sense of closure, Frasier could summarize the key takeaways from their conversation, providing Russell with a sense of direction and empowerment.
5.  Consider adding a subtle nod to Frasier's own personal struggles, perhaps a hint of his own feelings of restlessness or discontent, to humanize his character and add depth to the scene.

Here's an example of how you could conclude the scene:

FRASIER
I think the key to breaking free from that rut is to re-examine your priorities. What are your passions, Russell? What makes you feel alive?

RUSSELL (V.O.)
I...I don't know. I used to love playing music, but I haven't picked up an instrument in years.

FRASIER
That's a great starting point. Why not try taking up a new hobby? You might be surprised at how it can reignite your spark.

RUSSELL (V.O.)
That sounds like a good idea. Thank you, Doctor Crane.

FRASIER
You're welcome, Russell. Remember, it's never too late to make a change. And if you ever need any more guidance, you know where to find me.

As the conversation comes to a close, Frasier could offer a parting remark, such as, "Take care, Russell. And don't forget to tune in to KACL for more expert advice." This would leave the audience with a sense of closure and a hint of Frasier's signature style.

1. General Query
2. Scene Feedback
3. Finish Scene
4. Extend Scene
5. Shorten Scene
6. Exit
Select an option: 6
```

## Modifying Settings

The settings can be modified using the data/settings.json file:

```json
{
  "Model": {
    "Context": 131072,
    "File": "Llama-3.2-3B-Instruct-Q5_K_M.gguf",
    "Role": "You are a helpful writing assistant. Your output must contain only the requested information. Preambles, postambles, pleasantries, and task confirmations, are strictly prohibited.",
    "URL": "https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-GGUF/resolve/main/Llama-3.2-3B-Instruct-Q5_K_M.gguf?download=true"
  },
  "Query": {
    "Extend Scene": "Below is a summary of my script, followed by the scene I am currently working on. Provide suggestions on how I can extend this scene by approximately {minutes} minutes.\n\n{summary}\n\n{scene}",
    "Finish Scene": "Below is a summary of my script, followed by the scene I am currently working on. Provide suggestions on how I can finish this scene, with the target length of {minutes} and scene objective: {objective}.\n\n{summary}\n\n{scene}",
    "Scene Feedback": "Below is a summary of my script, followed by the scene I am currently working on. Provide suggestions on how I can improve this scene.\n\n{summary}\n\n{scene}",
    "Shorten Scene": "Below is a summary of my script, followed by the scene I am currently working on. Provide suggestions on how I can shorten this scene by approximately {minutes} minutes.\n\n{summary}\n\n{scene}",
    "Summarise Scene": "Summarise the following scene, making it as short as possible while including details of important conversations and plot points.\n\n{scene}",
    "Token Limit": "Your response to this query must be {maximum_size} tokens or less.\n\n{prompt}"
  },
  "Script": {
    "Action Tags": [
      "Action"
    ],
    "Character Tags": [
      "Character"
    ],
    "Dialogue Tags": [
      "Dialogue"
    ],
    "Heading Tags": [
      "Heading"
    ],
    "Normal Tags": [
      "Normal Text"
    ],
    "Parenthetical Tags": [
      "Parenthetical"
    ],
    "Scene Tags": [
      "Scene Heading"
    ],
    "Shot Tags": [
      "Shot"
    ],
    "Transition Tags": [
      "Transition"
    ]
  }
}
```

In particular, you should add any custom headings to the appropriate tags section. You can also modify the AI's role and the specifics of each type of query.
