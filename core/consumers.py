# app/consumers.py
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class SessionConsumer(AsyncWebsocketConsumer):
    users = set() 

    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['session_name']
        self.room_group_name = f'session_{self.room_name}'

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()
        SessionConsumer.users.add(self.channel_name)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_joined',
                'count': len(SessionConsumer.users)
            }
        )

    async def disconnect(self, close_code):
        SessionConsumer.users.discard(self.channel_name)
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_left',
                'count': len(SessionConsumer.users)
            }
        )
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        # WebRTC signals (offer/answer/candidate)
        await self.channel_layer.group_send(
            self.room_group_name,
            {'type': 'signal_message', 'data': data}
        )

        # Chat message
        if 'message' in data:
            await self.channel_layer.group_send(
                self.room_group_name,
                {'type': 'chat_message', 'message': data['message']}
            )

        # Reaction
        if 'reaction' in data:
            await self.channel_layer.group_send(
                self.room_group_name,
                {'type': 'reaction_message', 'emoji': data['reaction']}
            )

    async def signal_message(self, event):
        await self.send(text_data=json.dumps(event['data']))

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({'chat': event['message']}))

    async def reaction_message(self, event):
        await self.send(text_data=json.dumps({'reaction': event['emoji']}))

    async def user_joined(self, event):
        await self.send(text_data=json.dumps({'user_count': event['count']}))

    async def user_left(self, event):
        await self.send(text_data=json.dumps({'user_count': event['count']}))
