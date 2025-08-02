from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile, FamilyMember

User = get_user_model()

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['dni', 'birth_date', 'nationality', 'address']

class FamilyMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = FamilyMember
        fields = ['id', 'name', 'relation', 'dni', 'birth_date', 'nationality']

class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(required=False)
    family_members = FamilyMemberSerializer(many=True, required=False)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone', 'is_verified', 'ad_free', 
                  'receive_appointment_notifications', 'receive_lote_notifications',
                  'profile', 'family_members']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        profile_data = validated_data.pop('profile', None)
        family_members_data = validated_data.pop('family_members', [])
        
        user = User.objects.create_user(**validated_data)
        
        if profile_data:
            UserProfile.objects.create(user=user, **profile_data)
            
        for member_data in family_members_data:
            FamilyMember.objects.create(user=user, **member_data)
            
        return user

    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', None)
        family_members_data = validated_data.pop('family_members', None)
        
        # Update user fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
            
        if 'password' in validated_data:
            instance.set_password(validated_data['password'])
            
        instance.save()
        
        # Update profile
        if profile_data:
            profile = instance.profile
            for attr, value in profile_data.items():
                setattr(profile, attr, value)
            profile.save()
            
        # Update family members
        if family_members_data is not None:
            current_members = list(instance.family_members.all())
            
            # Update or create members
            for member_data in family_members_data:
                member_id = member_data.get('id', None)
                if member_id:
                    member = next((m for m in current_members if m.id == member_id), None)
                    if member:
                        for attr, value in member_data.items():
                            setattr(member, attr, value)
                        member.save()
                        current_members.remove(member)
                else:
                    FamilyMember.objects.create(user=instance, **member_data)
                    
            # Delete removed members
            for member in current_members:
                member.delete()
                
        return instance